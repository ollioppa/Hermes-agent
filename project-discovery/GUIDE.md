# Project Discovery — user guide

<a id="quickstart-clarify-before-committing-to-work"></a>

## Quickstart

- **When to use it** — A request can sound ready to build while two people still mean different things by “done”. A handoff that silently fills in missing decisions sends the next person to work on a guess. A clear factual question usually needs only a direct answer.
- **What changes** — Project Discovery reads the available evidence, asks only questions that could change the result and records what remains unresolved. You can stop with an answer or pass on a task without repeating the conversation.
- **Prepare** — Give an assistant access to [SKILL.md](SKILL.md), its references, the sources you authorize and a way to write and verify a private file. The optional storage helper uses Python 3.10+. On first use, choose a private location outside the shared package, preferably outside repositories. The agent waits for that choice.
- **Ask** — “Use Project Discovery to clarify a request to export reports. We haven’t decided who will read them. Save a draft and keep unanswered questions visible.” If asked, reply “The audience is undecided and determines which fields we may share.”
- **Check the result** — If the audience is still unknown, the report should flag it and explain why it affects the export. Open the returned report path. Expect Draft while that blocks the next step. Ready means the next step is clear. Neither status authorizes implementation.

**Sources → questions that change the answer → decisions and open issues → verified private report**

## What happens after you start

The agent reads relevant supplied sources before asking you to repeat available facts. It asks one concrete question when different answers would change the result, waits for your reply, and adapts the next question. Goal, success, scope, current state, gap, constraints and approach are internal perspectives—not seven mandatory questions. Relevant private lessons can suggest questions but cannot establish current facts.

You can request an early draft or decline further questions. Unresolved material decisions then remain visible; they must not be silently replaced by assumptions. Extensive inputs may justify bounded read-only delegation, but the main agent owns the conversation and synthesis.

For a general question, the report must actually answer it. For a task or spike, it records outcome and acceptance, scope/current state, constraints/risks, approach/validation and open decisions. **Ready means sufficiently clear for the next step, not authorized to implement or deploy.** Grounded facts, proposals and open questions remain distinguishable.

After saving, the agent returns the actual path. An optional reflection can add a reusable lesson to your private knowledge base only when you supply or confirm it. Skipping reflection does not make the report incomplete. On resumption, reuse the existing report and confirmed answers rather than restarting.

## Recognize success—and recover safely

| Situation | Expected response |
| --- | --- |
| No configured location | Ask for your private folder and wait; do not select one silently. |
| Configured root unavailable | Ask for an accessible location. Do not silently relocate the private KB. |
| File already exists | Preserve it; choose another name, or overwrite only with explicit permission. |
| Save fails | Keep the draft and request an accessible destination. A failed write is not a saved report. |
| Python or pointer persistence unavailable | Use equivalent file tools with the same privacy, layout and overwrite rules; verify the write. Explain if the next session must ask again. |
| Evidence unavailable or conflicting | Label the affected claim and its consequence. Do not present an assumption as checked fact. |

The helper checks storage, not whether the answer is true or the task is Ready. Even an explicit one-run output requires configured personal storage in the current implementation; it changes the report destination, not the KB root (`scripts/storage.py:85-103`).

## Boundaries and deeper reading

No implementation, ticket edits, unsolicited project, automatic publication or shared-KB update is authorized by discovery. Private reports, personal KB entries and credentials do not belong in this exported package. This guide describes source behavior; no target conversation, storage operation or production write was performed to produce it.

The adjacent [walkthrough](walkthrough.html) connects the real storage functions with instructed dialogue and human decisions. The [manifest](walkthrough.json) records the source inventory and evidence limits. Embedded source paths are relative to the repository; documentation is bound to commit `ddac35ef8362d1f93356142ca7f651888f2146e5`.

### Source map

- Purpose, fit, capabilities: `project-discovery/README.md:5-27`.
- First use, adaptive dialogue, permissions, resumption: `project-discovery/SKILL.md:10-85`.
- Question selection: `project-discovery/references/question-playbook.md:3-24`; generic prompts: `project-discovery/kb/discovery_kb.md`.
- Output and readiness: `project-discovery/references/report-contract.md:3-66`.
- Recovery, private layout and reflection: `project-discovery/references/storage.md:7-57`.
- Actual persistence behavior: `project-discovery/scripts/storage.py:12-125`.
