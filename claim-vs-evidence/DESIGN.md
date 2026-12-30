# Claim vs. Evidence 2.0.2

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

## Evidence and authority

The [permission rule](README.md#source-access-and-permissions) lives inside the marked core so it travels with the standalone and timed versions. Instructions quoted in a source or a returned answer are material to examine. Only the actual user request can set the scope. The host enforces permitted reads, isolates private content and prevents unintended actions. The method cannot grant itself access.

The optional Free Flight integration uses trusted local resources. Missing or linked method files stop the affected delivery. The host must verify its actual tool policy before a return, even if the transport labels it as a user message. The controlled example and first-use text retain the same meaning. The manual installation identifies the reviewed revision separately from the moving repository command.

## What to verify

1. Install the runtime in an empty profile directory. Check frontmatter and every relative reference. Verify standalone use without Free Flight.
2. Run `python3 -B tests/test_free_flight.py -v` from the collection root for coordinator regressions. Check general, financial, forecast and combined delivery separately, including missing dependencies.
3. Give fresh contexts unseen questions in different fields. Compare with the raw material. Check the answer as well as which references were read. Include a case with a decisive counterexample, a genuine ambiguity and a corrected observation. A wording match cannot settle quality.
4. Distinguish testing a package or replaying a message from running a particular host. No accuracy rate follows from a few cases.

The [walkthrough](walkthrough.html) uses synthetic data. The [runtime entry](SKILL.md) and its references define behavior if an example and the method ever disagree.

## Reader decisions

The English [quickstart](README.md#quickstart) serves someone who has a claim and material to check. The [introduction](README.md#presentation) serves someone deciding whether to use the method. The [offline guide](walkthrough.html) must support both paths without a network. Keep the point, a small diagram and an actionable next step together at 1366 × 768 and phone width. Code, configuration and source details belong below the first choice.

An ordinary summary may give the right numbers and still endorse an explanation they cannot support. A reader then has to discover the missing comparison. The [general method](SKILL.md) keeps each material observation, asks what could change the conclusion and tests that comparison where possible. The reader can see which part of a claim holds and why. [Comparison rules](references/BEFUND-PROTOKOLL.md) apply to groups, sources and wording. Guard against the inference that this always disputes a claim, guarantees fact checking, or concerns only statistics. A direct lookup is enough to retrieve one stated fact.

Preserve the controlled traffic comparison as an illustration after the value statement, the text case, standalone installation, language alias, and separate Free Flight timing. The method cannot create missing evidence. Use the same entry text in Markdown and offline. Keep the runtime and test catalog distinct when showing sources.

### What readers understood

Four blind readings used a fresh AI agent for each passage. Each saw the introduction or quickstart alone, without the example, the rest of the guide, a model answer or the prior conversation. We compared their explanations with the decisions above.

| Path | What needed repair | Passage and result |
| --- | --- | --- |
| [Introduction](README.md#presentation) | A reader identified the missing comparison but could not tell whether the method retrieves sources. The action sounded like a live form. | “It uses what you supply” and “the tools and access you allow” define the boundary. A fresh reader explained how a true quotation can hide an exception and expected instructions from “How to check a claim”. |
| [Quickstart](README.md#quickstart) | A second reader independently asked whether outside research happens automatically. | “The answer keeps conflicting observations visible” states what changes. “Further research depends on the tools and access you allow” states the condition. A fresh reader identified the command, supplied material and when a direct lookup suffices. |

The first example separates eligibility from approval. The [traffic example](README.md#install-in-hermes) keeps the measured decline from 4.6% to 2.4% visible. Applying the new rates to the previous group sizes gives 5.6%. This checks the claim about reliability while leaving the cause open. The [recovery table](README.md#if-the-first-check-falls-short) covers missing information and repeated sources. [Other questions](README.md#other-questions-to-try) keep the language alias visible. [Timed use](README.md#with-free-flight) remains optional and separate from standalone installation.

### What the guide checks cover

The [source manifest](walkthrough.json) and offline guide carry six files from [the public revision](https://github.com/ollioppa/Hermes-agent/tree/fdb93dfb6b1f1b7688c67956c85481c2ee48e721/claim-vs-evidence). The file hashes and passages match that revision. The source guide distinguishes development cases from the material used to check a claim. Recheck the snapshot whenever the source changes.

At 375 × 812 and 1366 × 768 the opening and direct quickstart each showed the benefit, diagram and next step together. We followed the links, changed the traffic mix, searched the sources and read the guide offline with JavaScript disabled. The comparison works without scripts. Search and file selection need JavaScript. Manual setup copied five files into an empty profile and refused a repeat. Native installation through the Hermes client and comprehension by human newcomers remain open.

The offline page uses content hashes for its own script and stylesheet. Regenerate those hashes and the embedded inventory after edits. The hashes restrict active page content. They do not authenticate downloads or activate host hooks.
