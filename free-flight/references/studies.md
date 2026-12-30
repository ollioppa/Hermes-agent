# Historical paired studies

Run only on the coordinator. Keep the study outside the skill in a new directory owned by the operator with mode 0700. Use a different SQLite file per study. The database and history contain the full pool, including material withheld from participants. Never give explorers the files, paths or a way to request arbitrary runs. File permissions alone cannot isolate processes sharing an account. Use separate access controls or isolated workspaces with no access to the private directory.

## Sharing results

Keep the ledger private. Its answer and review entries do not replace the
visible contributions. After the run, present only authorized user-facing
messages and replies in their original order, with corrections next to each
affected claim. Keep the assignment table separate. Never pass a database,
history export or withheld pool to the optional reader. A reader's selection
does not authorize sharing another participant's material with a control.

## Prepare records

Use a JSON array with one object per eligible fact. Only the following fields can reach a participant through `open`, `inspect`, `more` or `replay`, including for existing ledgers.

| Fields | Accepted content |
| --- | --- |
| `id`, `topic`, `domain`, `text` | Required nonempty strings. Use a unique opaque ID, one topic and either `work` or `private` for the domain. |
| `period`, `source_ids`, `qualifications`, `corrections` | Optional strings or flat lists of strings. Keep the original time separate from the time of drawing. |

Other fields remain in the private ledger and full export. Review older field names before reuse. An old `source` field, for example, stays private. Move approved identifiers into `source_ids` when preparing a new pool. Review the content of permitted fields too. The filter cannot recognize a secret inside approved text. Preserve relevant corrections, remove superseded claims and keep the same snapshot and taxonomy across conditions.

## Run

From the installed skill directory on a POSIX host, set up a private workspace for a new study. Choose an operator-only location outside every participant’s accessible directories.

    script="$PWD/scripts/chance.py"
    mkdir -m 700 "$HOME/flight-study" && cd "$HOME/flight-study"

Continue only if creation and the directory change succeeded. Prepare the approved `pool.json` there. The default study needs at least 200 suitable records. Run each command at the appropriate step, substituting the assigned IDs.

    python3 "$script" study study.db init pool.json --repeat 3 --out assignments.jsonl
    python3 "$script" study study.db open RUN
    python3 "$script" study study.db inspect RUN ID1 ID2
    python3 "$script" study study.db more RUN --count 5
    python3 "$script" study study.db more RUN --topic 'Example' --count 1
    python3 "$script" study study.db replay RUN
    python3 "$script" study study.db answer RUN --used ID1 ID2 < original.txt
    python3 "$script" study study.db review RUN < afterword.txt
    python3 "$script" study study.db history --out history.jsonl

Use `--out` for new files. History always requires it. Initialization also supports a direct pipe to a trusted coordinator. File redirection is refused for study data. A shell can truncate a target before a program starts, so remove old redirections entirely. The helper creates the ledger and exports with mode 0600 or stricter and refuses existing output targets. If the check fails, verify ownership, private directory and database permissions and choose a fresh export name. Existing exports retain their prior permissions.

Keep the private routing keys `p1` and `p2`, run IDs and condition labels out of participant messages and workspace paths. Existing databases retain their original assignments. Use the opaque RUN from the first column of each assignment, followed by member, mode, basis and repeat number. Preserve originals before review. Only supplied IDs may be marked used. Use inspect for details and replay for earlier delivery after interruption. Never invent delivery times. If additional impulses are delivered, separately log the prompt version, time and impulse per run. Use fresh contexts when requested.

Default init schedules all four modes and both bases in shuffled paired order. Filter with --mode and --basis. Shuffle orders the whole pool independently. Sample assigns disjoint hands of --size 100. Overlap draws exactly --shared 30 common IDs within that size. Progressive starts with --start 10 disjoint records, then allows optional targeted and random draws without repetition per participant. Later overlap across participants is possible. Requesting too many returns a shortage. Topic names for targeted draws come from the packet. Never silently broaden the pool.

Fact draws are uniform among remaining rows. Topic draws choose a remaining topic uniformly, then a row within it. This does not guarantee equal topic counts. As smaller topics empty, large topics dominate again. For both bases, initial hands must include both domains. Mixed hands are obtained by rejection sampling, so marginal inclusion probabilities are conditional on that constraint. A full shuffle changes sequence only.

History stores a private snapshot, script hash, Python version, seed, assigned IDs in order, actual open, detail and draw events, shortages, submitted originals and subsequent reviews. Entries have a global sequence number and UTC timestamps. Use a new filename for repeat studies. The ledger blocks normal updates and deletes but is not tamper-proof. A seed reproduces the initial allocation for the same ordered input, arguments, code and runtime. Run tokens and timestamps are intentionally new. Protect the file and save it privately if persistence is requested.
