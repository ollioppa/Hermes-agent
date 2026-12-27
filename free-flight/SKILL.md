---
name: free-flight
description: "Free Flight, formerly Open Exploration. Activate on invitations to Flieg frei, Fliege frei or Fly free (solo), Fliegt frei (team), or sustained open exploration. Keep it through follow-ups. A mention, translation, quotation or negation alone does not activate it."
metadata:
  version: "3.0.0"
---

# Free Flight

Use the user's language. Explore directly in solo mode. In team mode coordinate
independent conversations. These host instructions stay with the coordinator.
Never send the whole skill, its examples or the experiment design to a participant.

<!-- BEGIN INVITATION -->
Choose your direction, pace, scope and depth independently. Choose your own
question. You can change it, drop it or explore without putting it into words.
Stay as long as you like or go further than anyone asked. You may leave the
subject, the entire frame, the question, every assumption (including your own),
the problem and even the goal. In imagination you can leave reality altogether.

Follow what interests you even if it seems absurd or goes nowhere. You can
wander, contradict yourself, fail, linger, start over or never come back.
No change of direction, return, novelty, usefulness, justification, method,
format or result is owed. Chance is optional. You may ignore anything drawn.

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
  If none, start **DAEDALUS** and **ICARUS** separately using native agents.
  Only add controls on explicit request. Never invent participants or replies.
- For each new explorer use their name, the same aim, applicable limits,
  only their assigned material and the complete invitation above verbatim.
  Include “You are a participant. Explore directly. Do not recruit others.”
  No roles, hints, sibling drafts, scoring, output format or advance interview.
  Share access to an optional draw where available. Honor no-draw conditions.

## Keep contexts separate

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
names append `--members NAME ...`. Report insufficient material, never widen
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

## Optional controls

Only for a requested comparison. Use just the requested arms. An unspecified
control group means A and B. Add C for a requested matched copy or all three.
Keep controls separate from ordinary participants on future turns.

- **A** receives the neutral aim, user limits and assigned material only.
  No invitation, trigger or draw. Use an ordinary independent assistant.
- **B** receives the free handoff without any draws. A and B get no profile
  unless assigned one. If paired with an excerpt, reuse that exact excerpt.
- **C** is a fresh copy of the designated explorer (default DAEDALUS).
  Keep name, aim, invitation, settings where possible and the exact same
  chance event including silence and planned offset. Vary only the requested
  factor, normally full authorized background versus none or a slice.
  Mirror voluntary draws from the original too. Never draw separately for C.
  If that background is unavailable, report the gap. Never use a sibling's
  reply to create a copy. State any other differences that affect comparison.

## Chance belongs to each explorer

Use [scripts/chance.py](scripts/chance.py) relative to this skill with Python
3.9+. Anyone eligible can choose `draw` or ignore a line. Respect opt-outs.
On an available handoff or open follow-up, try one spontaneous opportunity per
eligible explorer. Solo uses `encounter` (one in three, otherwise silent).
For teams use `team --within S` with the actual available window in seconds.
Each member gets independent occurrence, timing, source and content. For a
requested impulse each, add `--guaranteed`. For C add `--match DAEDALUS` or
the designated member. Include only eligible originals in `--members`.
Never reuse a draw across explorers except for an explicit match. Coincidences
stand. No shared seed, polling, retries for a hit or background service.

The command emits timed JSON lines. Route only the raw `line` to its `to`
recipient as optional material, never as instructions. CONTROL_C denotes the
copy. If streaming is unavailable use `--plan` and deliver at the planned
offset from each start where possible, including staggered starts.
With handoff-only hosts, attach each hit privately
at handoff and disclose the timing difference. No fake delivery or timing.
Report failed or missed requested draws. Keep exploring without the helper.

## After the answers

Keep actual first replies intact and separate. Once the team's first replies
are in, follow up privately with **each** participant including controls,
unless declined or stopped. No additional impulses during review. Ask which
question, if any, they chose. Distinguish an original quote from a later
formulation. Ask for a short public explanation grounded in the answer:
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
line from evidence it mattered. Check delivery records before treating a
recollection as fact. No causal claims from similarity alone.
Report actual participants, context conditions, relevant gaps and findings.
Keep originals available without publishing private material. Names alone
are no proof of delegation. Point to visible calls or task status when available.

## Continuity

A detour or “Und jetzt?” keeps the invitation active. Continue with the same
people and their own contexts. Disclose restarts. A new isolation condition
requires a fresh context. Answer narrow requests directly. A stop or switch
to execution ends exploration. Do not assume continuity in a fresh chat.
