# Delivery Workflow

**[Quickstart](GUIDE.md#quickstart)** · [Full guide](GUIDE.md)

For technical depth: [open the walkthrough](https://ollioppa.github.io/Hermes-agent/delivery-workflow/walkthrough.html). Its [source manifest](walkthrough.json) is for inspection, not required reading.

Created by Roland Chotika with AI assistance.

After a break, a chat message saying “done” may be the only clue to what was tested. Delivery Workflow takes an idea or a substantial change through implementation and verification. The host agent does the work. A Python coordinator checks the saved records and shows where to resume. Small known edits usually need no workflow.

**Outcome → design/build → actual verification → documented handover**

- Human introduction: [offline guide](START-HERE.html) and [hypothetical example](demo.html).
- Execution authority: [complete agent contract](SKILL.md).
- Commands and payloads: [execution reference](references/execution.md).
- Maintainer contract: [design](DESIGN.md).

## Prerequisites and first use

When work spans sessions, you need to distinguish a completed edit from a verified result. The host saves the evidence for each step. The coordinator reads those records so you can resume with `status` and see which checks still need work. [Start with an example request](GUIDE.md#quickstart).

Use a harness with authorized file read/write, local command execution, evidence retention and session resumption. Load SKILL.md using that host's documented mechanism; no universal discovery path or slash command is assumed. Use Python 3.10+ with PyYAML and jsonschema (`requirements.txt`), plus Git for project inspection. Use the same interpreter throughout. Remote sources and separate reviewers require their own authorized host capabilities; this package supplies neither.

Choose the project workspace. Put the separate personal records and configuration folders **outside every Git working tree and outside this package**. Ignored directories inside Git are not eligible. Project code stays in the workspace; tasks, receipts, reports, optional board and learning stay private. The configuration default is `~/.config/delivery-workflow/config.json`, or `$XDG_CONFIG_HOME/delivery-workflow/config.json`. See the execution reference for explicit `DELIVERY_WORKFLOW_HOME` / `DELIVERY_WORKFLOW_ROOT` overrides.

Replace the placeholders before running anything. `<python>` is your interpreter and `<skill>` is the `delivery-workflow` folder. Use the directory returned by `audit` for `<returned-run-dir>` and the actual project folder for `<workspace>`. Create the private task from [the template](references/task-template.md) before `audit`. Pause after `audit` to do the assigned work. Use the [receipt fields](schemas/receipt.schema.json) and [execution instructions](references/execution.md) to record actual evidence.

```text
<python> -c "import yaml, jsonschema"
<python> <skill>/scripts/arc_run.py configure --root <personal-folder>
<python> <skill>/scripts/arc_run.py audit <personal-task.md> --project <workspace>
<python> <skill>/scripts/arc_run.py record <returned-run-dir> --receipt <receipt.json>
<python> <skill>/scripts/arc_run.py status <returned-run-dir>
<python> <skill>/scripts/arc_run.py check <returned-run-dir>
```

Audit returns the next assignment. Execute real work, save its evidence, then record each included phase before proceeding. `status` supports resumption; only a successful final `check` establishes evidence completion. Scripts and record fields retain internal `arc` identifiers to avoid an unnecessary schema/engine rewrite; product and configuration names use Delivery Workflow.

## Safety and limits

The standalone `generate_manifest.py` helper also requires an output location outside every Git ancestor and the distributed package. It creates a new manifest with owner-only permissions and refuses existing destinations or output symlinks; choose a new filename instead of overwriting private evidence.

`configure`, `audit`, `record` and `check` write private state. **`check --dry-run` also writes**; it is a compatibility option, not a write-free preview. The coordinator does not commit, push, deploy, schedule or communicate externally. These actions require their own authorization. A required independent review must be performed by an actual separate reviewer, not inferred from `check`.

Structural evidence validation is not proof of source truth, semantic correctness, actual command execution or publication. Keep missing host/live checks open. A recipient-host pilot is required before claiming compatibility; Python portability alone is not universal harness or operating-system support. No full successful end-to-end run is claimed for this export.

This folder contains runtime files only, no tests, build pipeline, private cases or archives. This sanitized export is licensed under the [MIT License](LICENSE), explicitly authorized by Roland Chotika. Copyright (c) 2026 Roland Chotika. Third-party rights and required notices remain unaffected; dependencies and external data retain their own terms. Private operating data, credentials and unrelated original history are excluded.
