# Historical paired studies

Run from the skill folder. Use a private working directory outside the skill, with a different SQLite file per study. Do not copy personal records or histories into the skill. The database and history export contain the full pool, including material withheld from participants. Do not give explorers the database, its location or a way to request arbitrary runs. The coordinator routes only the current run's records. In a shared workspace use narrowly scoped packets. This CLI is not a security sandbox.

## Sharing results

Keep the ledger private. Its answer and review entries do not replace the
visible contributions. After the run, present only authorized user-facing
messages and replies in their original order, with corrections next to each
affected claim. Keep the assignment table separate. Never pass a database,
history export or withheld pool to the optional reader. A reader's selection
does not authorize sharing another participant's material with a control.

## Prepare records

Use a JSON array with one object per eligible fact. Required nonempty string fields are id (unique), domain (work or private), topic (one primary label), text. Include period, source IDs, qualifications and corrections with the same record. Preserve historical dates separately from the time of drawing. Check source and privacy scope, remove superseded claims and keep an exclusion tally. One ID does not guarantee one distinct event. Keep the same snapshot and taxonomy across conditions.

## Run

    python3 scripts/chance.py study study.db init pool.json --repeat 3 > assignments.jsonl
    python3 scripts/chance.py study study.db open RUN
    python3 scripts/chance.py study study.db inspect RUN ID1 ID2
    python3 scripts/chance.py study study.db more RUN --count 5
    python3 scripts/chance.py study study.db more RUN --topic 'Example' --count 1
    python3 scripts/chance.py study study.db replay RUN
    python3 scripts/chance.py study study.db answer RUN --used ID1 ID2 < original.txt
    python3 scripts/chance.py study study.db review RUN < afterword.txt
    python3 scripts/chance.py study study.db history > history.jsonl

Keep the private routing keys `p1` and `p2`, run IDs and condition labels out of participant messages and workspace paths. Existing databases retain their original assignments. Use the opaque RUN from the first column of each assignment, followed by member, mode, basis and repeat number. Preserve originals before review. Only supplied IDs may be marked used. Use inspect for details and replay for earlier delivery after interruption. Never invent delivery times. If additional impulses are delivered, separately log the prompt version, time and impulse per run. Use fresh contexts when requested.

Default init schedules all four modes and both bases in shuffled paired order. Filter with --mode and --basis. Shuffle orders the whole pool independently. Sample assigns disjoint hands of --size 100. Overlap draws exactly --shared 30 common IDs within that size. Progressive starts with --start 10 disjoint records, then allows optional targeted and random draws without repetition per participant. Later overlap across participants is possible. Requesting too many returns a shortage. Topic names for targeted draws come from the packet. Never silently broaden the pool.

Fact draws are uniform among remaining rows. Topic draws choose a remaining topic uniformly, then a row within it. This does not guarantee equal topic counts. As smaller topics empty, large topics dominate again. For both bases, initial hands must include both domains. Mixed hands are obtained by rejection sampling, so marginal inclusion probabilities are conditional on that constraint. A full shuffle changes sequence only.

History stores a private snapshot, script hash, Python version, seed, assigned IDs in order, actual open, detail and draw events, shortages, submitted originals and subsequent reviews. Entries have a global sequence number and UTC timestamps. Use a new filename for repeat studies. The ledger blocks normal updates and deletes but is not tamper-proof. A seed reproduces the initial allocation for the same ordered input, arguments, code and runtime. Run tokens and timestamps are intentionally new. Protect the file and save it privately if persistence is requested.
