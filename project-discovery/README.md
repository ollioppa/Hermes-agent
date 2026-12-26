# Project Discovery

**[Quickstart](GUIDE.md#quickstart)** · [Full guide](GUIDE.md)

For technical depth: [open the walkthrough](https://ollioppa.github.io/Hermes-agent/project-discovery/walkthrough.html). Its [source manifest](walkthrough.json) is for inspection, not required reading.

Created by Roland Chotika with AI assistance.

When a request leaves a decision open, a handoff can turn a guess into a requirement. Project Discovery asks the questions that affect the outcome and saves the answers alongside unresolved issues. The next person can see what still needs deciding before work begins.

**Sources → material question → user answer → saved answer/handoff**

## Start

If a request could mean two things, ask the agent to clarify it before implementation. Check the saved handoff for both the decisions and any remaining uncertainty.

1. Make [SKILL.md](SKILL.md) and its relative references available to your agent. No particular installation path or UI command is assumed.
2. Ask: “Use Project Discovery to clarify this question: …”. The agent reads relevant supplied evidence and asks only questions whose answers could change the result.
3. On first use, choose private storage. At completion, expect an actual saved report, its path and a brief answer. Check that the report separates facts from proposals and identifies what blocks the next step. For instance, if an undecided audience determines which fields may be exported, keep the export task in Draft. Ready means clear enough to proceed, without granting permission to execute.

Use an ordinary direct answer when the request is already clear. This method adds adaptive clarification, explicit evidence boundaries, a reusable handoff and optional user-confirmed learning—not a requirement for seven agents.

## Required capabilities

The main agent needs dialogue, access to authorized sources and verified file writes. Optional independent read-only delegation helps with extensive inputs; direct reading remains supported. The storage helper uses Python 3.10+ and the standard library. [Storage](references/storage.md) documents an equivalent file-tool fallback when Python or pointer persistence is unavailable. Git is needed only to validate a chosen storage location within a repository; it must already be ignored and untracked.

```text
python3 <package>/scripts/storage.py --help
python3 <package>/scripts/storage.py status
python3 -m unittest discover -s <package>/tests -p 'test_*.py' -v
```

Tests write temporary fixtures. Run with a private isolated HOME/config and temporary directory, not with production state. Do not weaken storage checks to accommodate a test environment.

## Explicit package allowlist

Runtime instructions: `SKILL.md`, `kb/discovery_kb.md`, `references/question-playbook.md`, `references/report-contract.md`, `references/storage.md`.

Runtime helper: `scripts/storage.py`.

Supporting material: `GUIDE.md`, `walkthrough.html`, `walkthrough.json`, `LICENSE`, `README.md`, `tests/test_storage.py`.

No case reports, private KB, credentials, historical runs or private maintenance plans belong in the package. The shared KB is generic guidance; user learning stays private. Existing `discovery-agent/location.json`, `discovery_kb.md`, `DISCOVERY_…` and CLI arguments are deliberately retained as compatible technical names, not installation claims.

## Origin and rights

Privately developed tools, voluntarily adapted for a separate use context; this export is not evidence of an employer assignment, endorsement or ownership. This sanitized export is licensed under the [MIT License](LICENSE), explicitly authorized by Roland Chotika. Copyright (c) 2026 Roland Chotika. Third-party rights and required notices remain unaffected; dependencies and external data retain their own terms. Private operating data, credentials and unrelated original history are excluded.
