# Claim vs. Evidence 2.0.1

## Decision record

A source can be accurate yet contribute little to a specific claim. Preserve what it says and allow the weight assigned to it to change. Revisions must remain traceable. An unsuccessful argument may be rejected outright. An open question may remain open.

The [runtime](SKILL.md) first fixes the question and its scope. It records observations before interpreting them. It then asks which missing comparison could most change the answer and carries it out where feasible. The conclusion should identify what changed as a result. The reader needs the evidence and its implications, without a prescribed report length.

## Boundaries

| Resource | Use | Exclude |
| --- | --- | --- |
| [Core](SKILL.md) | All applicable requests, including short qualitative ones | Quoted names and negations |
| [Evidence protocol](references/BEFUND-PROTOKOLL.md) | Source dependence, groups, denominators, alternative baselines, constraints | Irrelevant checklists |
| [Forecast audit](references/PROGNOSE-AUDIT.md) | Requested forecasts and retrospective scoring | An automatic prediction after every observation |
| [Finance](references/FINANZ-MAKRO.md) | Relevant market and macro mechanisms | Other fields, even if they mention a price or a bank |
| [Development cases](references/REGRESSION.md) | Maintenance and test design only | Live analysis and explorer messages |

Direct use follows the user's question. The host can select this method for a substantive market question. During [Free Flight](../free-flight/DESIGN.md) the host must respect the explicit timing choice, including off. The method has no authority to open another turn.

## Portable delivery

The standalone entry contains the full general method. Its marked core is the only copy of those instructions. For an isolated author, the coordinator uses that core plus the evidence protocol and only the applicable optional modules. It strips discovery metadata and routing instructions. An unmarked legacy financial entry cannot establish a domain-neutral opening. The coordinator may still use the recognized legacy entry for explicit financial delivery. See the [handoff contract](../free-flight/references/nicht-glaetten.md).

## What to verify

1. Install the runtime in an empty profile directory. Check frontmatter and every relative reference. Verify standalone use without Free Flight.
2. Run `python3 -B tests/test_free_flight.py -v` from the collection root for coordinator regressions. Check general, financial, forecast and combined delivery separately, including missing dependencies.
3. Give fresh contexts unseen questions in different fields. Compare with the raw material. Check the answer as well as which references were read. Include a case with a decisive counterexample, a genuine ambiguity and a corrected observation. A wording match cannot settle quality.
4. Distinguish testing a package or replaying a message from running a particular host. No accuracy rate follows from a few cases.

The [walkthrough](walkthrough.html) uses synthetic data. The [runtime entry](SKILL.md) and its references define behavior if an example and the method ever disagree.
