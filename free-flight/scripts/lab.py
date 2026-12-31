"""Fresh computation only. No shell, broker, network or host workspace in a run."""
import os
from pathlib import Path
import shutil
import signal
import secrets
import subprocess
import sys
import sysconfig
import tempfile

LIMIT = 48_000
IMAGE = "python:3.12-slim"


def linux_filter():
    """Allow numerical Python and local scratch I/O. Default to EPERM."""
    import ctypes as c
    lib = c.CDLL("libseccomp.so.2")
    lib.seccomp_init.restype = c.c_void_p
    lib.seccomp_init.argtypes = [c.c_uint32]
    lib.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
    lib.seccomp_rule_add.argtypes = [c.c_void_p, c.c_uint32, c.c_int, c.c_uint]
    lib.seccomp_export_bpf.argtypes = [c.c_void_p, c.c_int]
    lib.seccomp_release.argtypes = [c.c_void_p]
    context = lib.seccomp_init(0x00050001)
    if not context:
        raise RuntimeError("No seccomp context")
    fd = os.memfd_create("lab")
    calls = """
    read write wait4 waitid exit exit_group readv writev pread64 pwrite64 close
    close_range fstat lstat newfstatat stat statx access faccessat faccessat2
    openat open getdents64 lseek readlink readlinkat getcwd chdir fchdir getrandom
    mmap mremap munmap madvise mprotect brk arch_prctl set_tid_address
    set_robust_list rt_sigaction rt_sigprocmask rt_sigreturn sigaltstack clock_gettime
    clock_nanosleep gettimeofday getrusage time times uname getuid getgid geteuid
    getegid getpid gettid getppid sched_getaffinity sched_yield getrlimit prlimit64
    futex rseq fcntl ioctl execve mkdir mkdirat unlink unlinkat rmdir truncate
    ftruncate fsync fdatasync rename renameat renameat2 chmod fchmod umask dup dup2
    dup3 statfs fstatfs nanosleep poll ppoll select pselect6 preadv pwritev fadvise64
    sendfile copy_file_range getcpu restart_syscall
    """
    try:
        for name in calls.split():
            nr = lib.seccomp_syscall_resolve_name(name.encode())
            if nr >= 0 and lib.seccomp_rule_add(context, 0x7fff0000, nr, 0):
                raise RuntimeError("Cannot install lab restrictions")
        if lib.seccomp_export_bpf(context, fd):
            raise RuntimeError("Cannot export lab restrictions")
        os.lseek(fd, 0, 0)
        return fd
    except BaseException:
        os.close(fd)
        raise
    finally:
        lib.seccomp_release(context)


def linux_command(fd):
    arch = sysconfig.get_config_var("MULTIARCH")
    if arch not in {"x86_64-linux-gnu", "aarch64-linux-gnu"}:
        raise RuntimeError("Unsupported lab platform")
    ver = f"python{sys.version_info.major}.{sys.version_info.minor}"
    std = "/python/lib/" + ver
    site = std + "/site-packages"
    cmd = ["/usr/bin/prlimit", "--cpu=25", "--as=1610612736", "--fsize=2097152",
           "--nofile=64", "--core=0", "--", "/usr/bin/bwrap", "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-uts",
           "--new-session", "--die-with-parent", "--clearenv", "--cap-drop", "ALL",
           "--ro-bind", "/usr/lib/"+arch, "/lib/"+arch,
           "--ro-bind", str(Path(sys.executable).resolve()), "/python/bin/python3",
           "--ro-bind", sysconfig.get_path("stdlib"), std, "--tmpfs", site]
    if arch.startswith("x86"):
        cmd += ["--ro-bind", "/usr/lib64", "/lib64"]
    else:
        cmd += ["--ro-bind", "/lib/ld-linux-aarch64.so.1", "/lib/ld-linux-aarch64.so.1"]
    for name in ("numpy", "numpy.libs", "scipy", "scipy.libs"):
        path = Path(sysconfig.get_path("purelib")) / name
        if path.is_dir() and not path.is_symlink():
            cmd += ["--ro-bind", str(path), site+"/"+name]
    return cmd + ["--remount-ro", site, "--dir", "/dev", "--dev-bind", "/dev/null",
                  "/dev/null", "--ro-bind", "/dev/urandom", "/dev/urandom",
                  "--size", "67108864", "--tmpfs", "/tmp", "--chdir", "/tmp",
                  "--setenv", "HOME", "/tmp", "--setenv", "OPENBLAS_NUM_THREADS", "1",
                  "--setenv", "OMP_NUM_THREADS", "1", "--seccomp", str(fd), "--",
                  "/python/bin/python3", "-I", "-B", "-"]


def container_command(engine, name):
    binary = shutil.which(engine)
    if not binary or engine not in ("docker", "podman"):
        raise RuntimeError("No installed local container engine")
    uid = os.getuid()
    sockets = ([Path("/var/run/docker.sock"), Path.home()/".docker/run/docker.sock"]
               if engine == "docker" else [Path(f"/run/user/{uid}/podman/podman.sock"),
                                            Path("/run/podman/podman.sock")])
    endpoint = next((p for p in sockets if p.is_socket() and p.stat().st_uid in (0, uid)), None)
    if not endpoint:
        raise RuntimeError("No local engine socket")
    source = [binary, "--host" if engine == "docker" else "--url", "unix://" + str(endpoint)]
    return source + ["run", "--name", name, "--rm", "-i", "--pull=never", "--network=none",
            "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
            "--user=65534:65534", "--pids-limit=16", "--memory=512m", "--cpus=1",
            "--ulimit", "cpu=24:25", "--ulimit", "nofile=64:64", "--ulimit", "core=0",
            "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=64m", "--workdir=/tmp",
            "--entrypoint=python3", IMAGE, "-IBS", "-"]


def execute(code, engine):
    """Bound output, elapsed time and CPU. Never retry as a host process."""
    import selectors
    import time
    fd = linux_filter() if engine == "bwrap" else None
    try:
        name = "lab-" + secrets.token_hex(16)
        cmd = linux_command(fd) if fd is not None else container_command(engine, name)
        env = {} if fd is not None else {k: os.environ[k] for k in
                ("HOME", "PATH", "XDG_RUNTIME_DIR") if k in os.environ}
        with tempfile.TemporaryFile() as inp, selectors.DefaultSelector() as sel:
            inp.write(code.encode())
            inp.seek(0)
            with subprocess.Popen(cmd, stdin=inp, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, env=env, start_new_session=True,
                                  pass_fds=(fd,) if fd is not None else ()) as proc:
                deadline = time.monotonic() + 35
                output = bytearray()
                sel.register(proc.stdout, selectors.EVENT_READ)
                try:
                    while True:
                        if not sel.select(max(0, deadline-time.monotonic())):
                            raise TimeoutError("Lab timed out")
                        chunk = os.read(proc.stdout.fileno(), 8192)
                        if not chunk:
                            break
                        output += chunk
                        if len(output) > LIMIT:
                            raise ValueError("Lab output limit exceeded")
                    status = proc.wait(timeout=2)
                finally:
                    if proc.poll() is None:
                        try:
                            os.killpg(proc.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                        if fd is None:
                            subprocess.run(cmd[:3] + ["rm", "--force", name], env=env,
                                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                           stderr=subprocess.DEVNULL, timeout=10, check=True)
                text = output.decode(errors="replace")
                return (text or ("Lab failed" if status else "No output."), bool(status))
    finally:
        if fd is not None:
            os.close(fd)


def available(engine):
    try:
        result = execute("print(17*19)", engine)
        return result == ("323\n", False)
    except (OSError, RuntimeError, ValueError, AttributeError, subprocess.SubprocessError):
        return False
