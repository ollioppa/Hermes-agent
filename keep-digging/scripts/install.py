"""Copy runtime assets from a reviewed collection into a new Hermes skill folder."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

ROOT=Path(__file__).resolve().parents[1]
DEPS=("free-flight","claim-vs-evidence")


def install(source, target):
    if not (source/"SKILL.md").is_file() or source.is_symlink():
        raise ValueError("Missing or linked package: "+source.name)
    with tempfile.TemporaryDirectory(dir=target.parent,prefix=".stage-") as tmp:
        stage=Path(tmp)/source.name
        stage.mkdir()
        for item in ("SKILL.md","LICENSE","DESIGN.md","agents","references","roles","scripts"):
            p=source/item
            if p.is_symlink():
                raise ValueError("Linked asset")
            if p.is_file():
                shutil.copyfile(p,stage/item)
            elif p.is_dir():
                if any(f.is_symlink() for f in p.rglob("*")):
                    raise ValueError("Linked asset")
                shutil.copytree(p,stage/item,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        if target.exists() or target.is_symlink():
            raise ValueError("Refusing to overwrite "+str(target))
        stage.rename(target)


def main():
    home=Path(os.environ.get("HERMES_HOME") or Path.home()/".hermes")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir",type=Path,default=home/"skills")
    parser.add_argument("--include-dependencies",action="store_true")
    args=parser.parse_args()
    base=args.skills_dir.expanduser().resolve()
    if base.is_relative_to(ROOT.parent):
        parser.error("Choose a skills folder outside the source collection")
    base.mkdir(mode=0o700,parents=True,exist_ok=True)
    if (base/"keep-digging").exists() or (base/"keep-digging").is_symlink():
        parser.error("Keep Digging already exists. Review it before upgrading.")
    for name in DEPS:
        destination=base/name
        if not destination.exists() and args.include_dependencies:
            install(ROOT.parent/name,destination)
        if destination.is_symlink() or not (destination/"SKILL.md").is_file():
            parser.error("Install the trusted dependency first: "+name)
    install(ROOT,base/"keep-digging")
    if (base/"drill"/"SKILL.md").is_file():
        print("Previous Drill installation left unchanged. Check /keep-digging before switching.")
    print("Keep Digging installed in",base/"keep-digging")


if __name__=="__main__":
    main()
