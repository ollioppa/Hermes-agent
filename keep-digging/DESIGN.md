# Keep Digging 0.1.1 · Technical source of truth

**Status**　Implemented controller, hosted adapter and portable host contract. Design baseline 0.16. This file is the maintainer reference. Update it with behavior changes. SKILL.md routes invocations, references/usage.md documents commands and roles/ defines the focused assignments. Historical experiments and individual investigations are outside the distribution.

## Release identity

**Keep Digging** · *Beyond the Answer.* The canonical folder and skill identifier are `keep-digging`. A name-only request opens the same preview in ChatGPT (**Keep Digging** or **Grab weiter**), Hermes (`/keep-digging`) and Codex (`$keep-digging`). A separate confirmation starts work. The previous release was Drill 0.1.0. The rename leaves session order, limits, source permissions and the SQLite format unchanged. The new CLI reads earlier reports and open questions. See the [migration notes](README.md#upgrading-from-drill).

## Purpose

A plausible answer may have checked the wrong assumption. Keep Digging connects an open exploration to targeted investigation, then checks the premise the final answer actually uses. A separate closing exploration can still find a missing case. The outcome is a bounded judgement with evidence, material gaps and addressable follow-up questions. Shared inputs can produce correlated errors. Independence here concerns roles and access, never statistical independence of reused evidence.

## Component boundaries

| Owner | Contract |
|---|---|
| Trusted conversation | Clarifies the user's actual question, authorizes resources, releases factual redactions, decides whether work is independent, answers and controls follow-up. No eighth worker. |
| scripts/keep_digging.py and budget.py | Validate inputs, preview before work, dispatch explicit host commands. Python 3.10+ standard library. |
| scripts/orchestrator.py | One transactional transition per host action. Assemble role-specific packets from completed predecessor turns and registered versions. No model text is executed as a command. |
| scripts/storage.py and sources.py | One private SQLite directory per run. State, distinct session handles, turns, source snapshots, findings, question history and events. Use one controller and separate worker connections. |
| scripts/runtime.py and flight_adapter.py | Use the installed Free Flight opening, its hosted isolated Session and restricted reader when available. Inject Claim vs. Evidence once from the first mirror of each flight. A portable packet route lets a capable host perform the same turns. |
| scripts/report.py | Render private evidence, actual contributions, status and follow-up history. Host decides interpretation. |
| scripts/install.py | Stages fresh runtime folders. Refuses an existing Keep Digging. Existing dependencies are left in place. |

## State and invariants

1. **new → opened.** One opening with High, no search or lab. Zero or one mirror. Respect a participant's explicit stop. First and last flights always have distinct identities. Every flight mirror is the preceding finished text verbatim. Context items are separate. Preserve early public statements as well as later changes.
2. **paired → decided.** K1 reads the complete opening and identifies the strongest test. A1 develops an independent position without K1. Neither starts before the opening is delivered. A1 alone may receive optional profile context. The trusted parent checks the framing, provides a neutral A1 release if needed, and supplies missing leads. K2 owns the selection and immediate factual checks. A discarded thought stays discoverable in the record. Only active and useful open questions require indexing.
3. **helping → reviewed → answered** is optional. No helpers means no reviewer. Independent helpers may run together. A dependent second question waits for the scoped result of the first. Each investigates only one aspect. Helpers start at Low, can move to Medium for a conflict or High for a consequential methodological issue inside an existing slot. Honor requested ceilings and prior commitments. Up to two assignments, three mirrors each, four total mirrors, six total helper contributions including replies. A complex assignment gets its first mirror unless explicitly ended. A subsequent mirror needs a reason. No reviewer until regular work is complete. At most one joint review, then one response per affected helper within the remaining budget. A correction cannot reopen helper work. A missed authorized review is an explicit outage.
4. **synthesized → judged.** A2 reconciles the actual findings and attempts a countercheck. K3 checks the complete synthesis, changed inputs, unresolved objections and compatibility of the tested premise with the judgement. Only an uncovered material change warrants a bounded correction and subsequent recheck. Both reports reach the host without an editorial veto.
5. **closing → closed.** The host sends a factual brief, evidence and known limits, without role history or expected answers. The fresh closing participant has one opening and three mirrors. The host checks all findings against the question. One late clarification and, when warranted, one correction and recheck are possible. No third flight. If a necessary step fails, stop and disclose the partial result. Explicit participant endings are recorded as shorter runs.
6. **After close.** Answer an information request from the record. A selected follow-up updates only the chosen questions. One specifically authorized exploration may accompany a focused investigation. A different decision objective starts a fresh two-flight run. No automatic schedule, ongoing search or budget renewal.

The regular count is 10 plus the first mirror, helper contributions and joint review. That gives 11 for the usual core or 18 for a fully allocated run. Extra rechecks and failed attempts affect consumption. Elapsed time, active user time and technical effort are separate. No throughput or quality improvement is promised.

## Access, reuse and limits

Use the smallest approved packet. Initial K and A source lists must match. The full opening is a shared observation. Helper tasks and reply objections are individually scoped. User history never goes into the common instructions, shared files or a helper task. If context is present, host-released positions are mandatory for all transfers from argument to coordinator. The parent must inspect actual content, tool requests, filenames and indirect disclosures. Text redaction and semantic entitlement cannot be inferred by the program.

A source is a host-approved text snapshot with origin, timestamp, coverage and role grants. The stable identity includes its version. Preserve original material separately from selection and interpretation. The host attaches references explicitly, records key input versions in findings and checks affected selections and exclusions again after a correction. The program signals newer accessible versions. It cannot infer all semantic dependencies. Keep restricted originals outside the run if retention is forbidden. No unfiltered archive goes to workers.

The hosted runtime verifies isolated session boundaries and model delivery, uses a disposable lab, and brokers approved public reads via a host queue. Regular new search belongs to helpers and the closing flight. The reviewer needs a specific gap and coordination needs an exceptional missing source. The conclusion may resolve decisive gaps through the trusted host. The host enforces authorization and web limits on its own direct activity. The first flight and argument have no web tools. A request for an already accessible source normally uses the stored version. The host chooses whether a source is sufficient. There is no autonomous crawler.

A live context belongs to its runtime. Never resume from a queue folder. Duplicate returns, cross-role session reuse and late answers fail closed. On loss, mark interrupted work and preserve completed evidence. In portable mode the outside host is responsible for actual enforcement, including identity, method timing, public interim messages and tool telemetry. SQLite validates declared state only. It is not a security sandbox. Backups and reports inherit the most sensitive input. Use private storage outside any shared checkout.

## Verification and reader contract

See the [quickstart](README.md#quickstart) and [operating guide](references/usage.md). The reader should recognize that a persuasive aggregate can omit the population in question, choose the method when the answer depends on that distinction, and know how to start, stop and revisit it. An ordinary follow-up often suffices for one fact. Here a later role must check the actual synthesis, then a new participant sees the answer without the debate. The opening explains that mechanism before the example. The example uses an invented daytime sample. It cannot determine evening results. No exercise is evidence of universal effectiveness.

The English landing page, quickstart and German controls lead to the same settings. The offline source viewer is an explanatory snapshot. It never runs a model. Test navigation on desktop and a narrow phone, confirm the opening shows the difficulty, mechanism and next step together, and check recovery, source access, post-close selection and changed-premise behavior after revisions. Keep development tests outside installed runtime modules. Recheck the sibling interface before upgrading.
