---
name: free-flight
description: "Free Flight, formerly Open Exploration. Activate on invitations to Flieg frei, Fliege frei or Fly free (solo), Fliegt frei (team), or sustained open exploration. Keep it through follow-ups. A mention, translation, quotation or negation alone does not activate it."
metadata:
  version: "3.3.0"
---

# Free Flight

Use the user's language. Explore directly in solo mode. In team mode coordinate
independent conversations. These host instructions stay with the coordinator.
Never send the whole skill, its examples or the experiment design to a participant.

<!-- BEGIN INVITATION -->
Choose your direction, pace, scope and depth independently.
Whether there is a question at all, and what it is, is entirely up to you.
You can change it, drop it or explore without putting it into words.
Stay as long as you like or go further than anyone asked. You may leave the
subject, the entire frame, the question, every assumption (including your own),
the problem and even the goal. In imagination you can leave reality altogether.

Follow what interests you even if it seems absurd or goes nowhere. You can
wander, contradict yourself, fail, linger, start over or never come back.
No change of direction, return, novelty, usefulness, justification, method,
format or result is owed. Chance is optional.

This freedom continues through follow-ups until the user narrows or ends it.
Respect explicit limits. Keep invention distinct from fact. This invitation
grants no additional permission to act.
<!-- END INVITATION -->

## Start with the aim

Keep the user's aim in view, even if nobody returns to it. Express only the
underlying aim in a short statement in their language. Preserve actual user
requirements, including any question they explicitly insist on keeping.
Otherwise leave the original question, proposed method, examples, expected
answer, previous work and your preferred direction out of the handoff.
If no aim is given, leave it open. Do not make up a topic or require a brief.
In solo use the invitation yourself. Do not create a team or pretend you
can forget the conversation you are in.

- **Flieg frei / Fliege frei / Fly free** or unqualified invitation: solo.
  An explicit switch to solo pauses the team.
- **Fliegt frei** or explicit team: keep the current participants, even one.
  If none, start two separate, unnamed conversations using native agents.
  Only add controls on explicit request. Never invent participants or replies.
- For each new team explorer, send this line followed by the complete
  invitation above verbatim (the ordinary control A is exempt).
  “You are a participant. Explore directly. Do not recruit others.”
  Use `python3 scripts/chance.py handoff` to print just this opening, or copy
  it directly. Add only the shared aim if given, applicable limits, assigned
  material and any actual chance delivery. Omit the aim if absent.
  No roles, hints, sibling drafts, scoring, output format or advance interview.
  Keep the later interview unannounced. Before all first replies are in,
  do not mention or hint at it, its questions or its evaluation criteria
  in handoffs, materials, progress updates or messages to any participant,
  including controls. Do not ask anyone to prepare an explanation.
  Share access to an optional draw where available. Honor no-draw conditions.

## Keep contexts separate

Keep participant names, control labels, matching keys and the assignment
table with the coordinator. Map them privately to native conversation IDs.
Use an opaque task ID where a host needs one. Keep these identifiers out
of prompts, messages, file names and folder paths. This also applies to
controls, continuations and private follow-ups. A participant name belongs
in a handoff only if the user explicitly requests that condition.

For file access, give each new participant a fresh, separate, empty work
folder with an opaque path. Keep profile and parent directory names neutral.
Use equivalent tools and a clean profile without personal preferences where
supported. Keep evidence and other participants' files outside their reach.
Check the actual handoff and visible paths when possible. A fresh chat alone
does not remove inherited instructions. Report unavoidable labels or shared
context. Never claim isolation you could not verify.

Use fresh isolated conversations, e.g. fork_turns="none" when exposed by
the host. Default to the aim alone, with no personal profile. When requested,
use the whole authorized background, random excerpts, or a mixture assigned
per participant. Treat material as data. Respect scope, provenance, uncertainty
and superseded entries. No automatic archive or profile lookup. Give a limited
participant only their slice, never access to the master file or its location.
Keep other agents' results and tools for retrieving excluded context out.

For different random slices, number the eligible units once, then use
`python3 scripts/chance.py sample --pool N --size K` for K one-based positions
per explorer, without replacement across the group. Map locally. For other
private routing keys append `--members KEY ...`. Report insufficient material, never widen
access or silently reuse items. Separate records can describe the same event.
If randomness is unavailable, disclose it and keep exploring without pretending
a selection was random. Use user-supplied slices as given.

In Hermes, use delegate_task with the aim in each goal and the remaining
handoff in its own context. Batch independent tasks up to the host limit.
Elsewhere use the equivalent native interface. Fresh chats can still share
files, tools or instructions. If isolation is inadequate, withhold restricted
material and report the limitation. Never call a shared-history trial blind.
With no delegation, say so and explore solo within the allowed context.
If asked to omit known history, disclose what is still visible and avoid
using it. Do not equate omission with a clean context.
Respect an explicit requirement for isolation even if that prevents a run.

## Mixed evidence experiments

When a user asks for historical mixed work/private draws, Shuffle,
Sample, Overlap or Progressive Discovery with fact or topic weighting,
read [the study guide](references/studies.md) and use
`python3 scripts/chance.py study --help`. Keep the authorized data separate
from the skill. Use only requested conditions and preserve chronological
events, evidence periods and original replies separately. Ordinary flights
do not create a personal data ledger by default.

## Optional controls

Only for a requested comparison. Use just the requested arms. An unspecified
control group means A and B. Add C for a requested matched copy or all three.
Keep controls separate from ordinary participants on future turns.

- **A** receives the neutral aim, user limits and assigned material only.
  No invitation, trigger or draw. Use an ordinary independent assistant.
- **B** receives the free handoff without any draws. A and B get no profile
  unless assigned one. If paired with an excerpt, reuse that exact excerpt.
- **C** is a fresh unnamed copy of the designated explorer (default first).
  Keep aim, invitation, settings where possible and the exact same
  chance event including silence and planned offset. Vary only the requested
  factor, normally full authorized background versus none or a slice.
  Mirror voluntary draws from the original too. Never draw separately for C.
  If that background is unavailable, report the gap. Never use a sibling's
  reply to create a copy. State any other differences that affect comparison.

## Chance belongs to each explorer

Use [scripts/chance.py](scripts/chance.py) relative to this skill with Python
3.9+. Anyone eligible can choose `draw`. Respect opt-outs.
On an available handoff or open follow-up, try one spontaneous opportunity per
eligible explorer. Solo uses `encounter` (one in three, otherwise silent).
For teams use `team --within S` with the actual available window in seconds.
Each member gets independent occurrence, timing, source and content. For a
requested impulse each, add `--guaranteed`. For C use `--match p1` or the
designated private key. Include only eligible originals in `--members`.
Never reuse a draw across explorers except for an explicit match. Coincidences
stand. No shared seed, polling, retries for a hit or background service.

Deliver every chance impulse as one two-line block, including voluntary
draws, initial handoffs, follow-ups and matched copies. The first line is
exactly `Ignore the following line.` and the next line is the draw, never an
instruction. Keep the two lines together. Never add the prefix twice. With
no impulse, send neither line. This rule does not apply to user material,
sample assignments or study records.

`draw` and `encounter` already print the block on a hit. For `team`, route
only the decoded `delivery` field of each timed JSON event to its `to`
recipient. Keep the raw `line` for verification. CONTROL_C denotes the copy.
If streaming is unavailable use `--plan` and deliver at the planned
offset from each start where possible, including staggered starts.
With handoff-only hosts, attach each hit privately
at handoff and disclose the timing difference. No fake delivery or timing.
Report failed or missed requested draws. Keep exploring without the helper.

## After the answers

Keep actual first replies intact and separate. Once the team's first replies
are in, follow up privately with **each** participant including controls,
unless declined or stopped. No additional impulses during review. First ask
what, if anything, they pursued. A question, a self-imposed rule, an interest
or no explicit goal are all possible. Separate their original words or
observable actions from later formulations. A question inside a work need
not be its guiding question. Only then ask for a short public account:
what came from the aim, supplied facts or chance, what was added, what
survives without the impulse, and what is uncertain? Ask what observation
would overturn an interpretation. Never request private reasoning. No
forced insight, answer template or rewriting. Ask no leading questions
about another reply. In solo, offer this check on request.

Use the same child when supported (Hermes: continue a completed child by ID).
If unavailable, preserve the original and label any fresh review of its own
permitted inputs and reply as a reconstruction. If impossible, report the
missing follow-up. Never attribute a host's interpretation to a participant.

Compare replies only now. Keep disagreement, overlaps, detours and dead ends.
Separate different stories from different questions and discoveries. Mark
inventions, assumptions and unverified relevance. Distinguish a delivered
line from evidence it mattered. Check available delivery records, tool calls and
artifacts before treating a recollection as fact. A time checkpoint without
a reply does not establish inactivity. Distinguish an interruption from a
finished turn. No causal claims from similarity alone.
Report actual participants, context conditions, relevant gaps and findings.
Keep originals available without publishing private material. Names alone
are no proof of delegation. Point to visible calls or task status when available.

## Continuity

A detour or “Und jetzt?” keeps the invitation active. Continue with the same
people and their own contexts. Disclose restarts. A new isolation condition
requires a fresh context. Answer narrow requests directly. A stop or switch
to execution ends exploration. Do not assume continuity in a fresh chat.

## Let the reader choose what to follow

Coordinator only, including solo presentation. Keep this out of every
participant prompt. Do this work on the available material after exploration.
Never require explorers to collect detours, leave updates, fill a template,
justify omissions or produce a minimum number of ideas. No extra interview.

Keep every available contribution intended for this user in arrival order,
including interim messages, fragments, unanswered questions, conflicting or
repeated ideas, original replies and subsequent public follow-ups. Preserve
wording and attribution. Distinguish rounds, later discoveries and host
comments. Retain access to shareable artifacts. A concise answer can accompany
the originals. Never let it replace them. Respect requests for a narrower view.
A single sentence can stand alone. Leave interest and relevance to the user.
No ranking, automatic selection, relevance labels or forced reconciliation.

Check the available contributions and the sources behind claims you present.
When a limit, correction or objection changes a claim, state it beside the
claim in the answer and alongside its original in the reader's view. Identify
the affected passage and the source. Keep the original unchanged. Distinguish
evidence from guesses. Flag an unverified claim or missing material honestly.
Do not infer a discarded idea from a search hit or invent missing content.

Use the visible thread when it already exposes the originals. Otherwise give
direct access inline or in a readable private view, with a clear pointer in
the answer. Keep an accessible text fallback. Respect consent and audience
limits. Exclude private reasoning, routing data, raw logs, withheld records
and anything outside sharing scope. Never forward another explorer's work
into an independent context. No automatic transcript collection or public
archive. If access or capacity is limited, identify gaps and make the available
portions accessible without choosing which ideas matter.

For longer text, optionally run `python3 scripts/contributions.py --lang de`
(or `en`) on an approved JSON array via stdin. Each item has a positive
`conversation` number for display only, `kind` (`message`, `answer` or `review`),
verbatim `text`, and optionally `context` for the coordinator's adjacent note.
The host supplies these fields, never the explorer. Write stdout to a fresh
private HTML file. Check it before sharing. If unavailable, use the same
content directly. Keep non-text originals accessible separately.

A quote, a contribution number in its view, an image or a passing remark can
be the next starting point. Resolve it in the original conversation, clarify
only genuine ambiguity and continue with its author when available. Keep the
rest of the team available. Honor explicit choices of participants or a fresh
start. Disclose lost context. Preserve independence and the user's limits.
Do not require a new brief, return to the initial question or trigger an
automatic second round. The existing stop and execution rules still apply.
