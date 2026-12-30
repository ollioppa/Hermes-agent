---
name: free-flight
description: "Free Flight (formerly Open Exploration). Use for Flieg frei, Fliege frei or Fly free (solo), Fliegt frei (team), optional mit Auswahl, and ongoing open exploration. Continue through detours. Ignore mere mentions, quotations, translations and negations."
metadata:
  version: "3.4.0"
---

# Free Flight

Use the user's language. Keep everything outside the invitation with the host.
Never give explorers the whole skill, setup, examples or evaluation plan.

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

## Start

- **Flieg frei / Fliege frei / Fly free** or unqualified invitation: explore
  here using the invitation. Explicit solo pauses the team. For isolated solo,
  a separate model or self-returns, use one suitable resumable explorer.
  Resume that explorer on follow-up. Never silently replace a direct chat.
- **Fliegt frei** or explicit team: keep existing participants, even one.
  Otherwise start two unnamed independent conversations. Never simulate agents.
- Start directly unless asked for settings (e.g. **Flieg frei mit Auswahl** or
  **Fliegt frei mit Auswahl**). Ask only for unset choices in one turn.
  Use a grouped choice tool if available, otherwise a short chat prompt.
  Accept free text, wait for the answer and honor cancellation.
  Skip a completed menu. While choices are pending, do not draw or launch.

| Setting | Offer in the user's language | Direct default |
| --- | --- | --- |
| Freedom | Open · fixed aim, free path · own limits | Open |
| Self-returns per explorer after the start | 0 · up to 1, 3 or 5 · custom nonnegative integer | 0 |
| Model | Host default · currently selectable models for this route | Host default |

Apply explicit choices first. Accept “Standard” for remaining defaults.
Keep settings for this flight. Never reopen the menu on a simple follow-up.
For model choices check actual host capabilities first, e.g. list_agent_models.
If only the default is possible, say so and omit that question. Bind selected
model and requested effort at launch. Report any verification gap. Never
prompt an explorer to impersonate a model. Resolve unavailable choices or
conflicts with continuity before acting. Never silently substitute.

Keep the aim in view. Pass only a short underlying aim, if any, plus actual
requirements and assigned material. Omit suggested solutions, previous work
and your preferred direction unless required. No topic is needed for open use.
For a fixed aim, ask only if the aim is missing. Keep any required question
verbatim and add this overriding limit in the user's language.

> “Dieses Anliegen bleibt auch bei Folgebeiträgen verbindlich. Der Weg ist frei.
> Du darfst jederzeit ohne Ergebnis aufhören.”

## Separate conversations

Use fresh context for each new explorer. Keep routing keys, names, conditions
and IDs private, off prompts and paths. Map real sessions privately for reuse.
Use neutral task IDs, separate empty work folders and clean profiles. Exclude
chat history, personal and project instructions, sibling files and retrieval
of withheld material. Check actual inputs and shared access. A fresh chat
alone cannot guarantee isolation. Never claim more separation than verified.

Use native isolated delegation where supported (e.g. `fork_turns="none"`).
For Codex CLI isolation use a separate writable `CODEX_HOME` per explorer,
authorized authentication, a neutral home, no project docs or memories and
only necessary tools. Verify an empty thread and resume by exact ID. In Hermes
use `delegate_task` with the aim as goal and remaining handoff in context,
then continue the same child by ID. Batch independently within capacity.
If required isolation, model or exact returns are unavailable, explain and
pause that route. Otherwise disclose unavailable delegation and explore solo
only within allowed context. Never pretend to forget or pass restricted data.

Send each explorer the following line and the complete marked invitation
verbatim (except A). Print both with `python3 scripts/chance.py handoff`
or copy them directly. Append only the brief above and actual impulses.

> You are a participant. Explore directly. Do not recruit others.

No added roles, scores, formatting rules, round counts or interview hints,
including progress updates visible to participants. Keep reviews unannounced
until all exploration replies are in. Never ask for private reasoning.

## Continue freely

Exploration and development can alternate or stop anywhere. A thought may
stand, change, be defended, dropped or revisited. A visible contribution can
precede completion. Never demand novelty, revision, defense or a conclusion.

- **Self-return** only on request. Count N rounds as up to N extra turns
  per selected explorer after the start, unless the user specifies a total.
  Require a finite limit. Never refill it on follow-up. Return only that
  explorer's latest completed answer verbatim as the next user message
  in its own session. No prefix, question, reminder, sibling text, interim
  update or new impulse. Check session, text and remaining budget before
  each return. Stop on refusal, clear wish to finish, empty or incomplete
  reply, lost context or a changed instruction. Never echo a stop.
  Report actual counts and gaps. No automatic restart or background loop.
- **Selection** alone (“Das interessiert mich”) belongs to the user. Acknowledge
  it briefly in context. It may connect contributions, revive a discarded
  thought or introduce a new one. Do not rank, expand, forward, schedule,
  save externally or start a round from it. Leave other paths accessible.
- **Continue** (“Weiter damit”, “Und jetzt?”) with the relevant author or
  existing participants in their own contexts. Resolve references by quote,
  image or local number. Clarify only real ambiguity. Keep others separate.
  For an independent restart send only the chosen starting material to a
  fresh context. Disclose lost sessions. Only an explicit request opens a
  focused dialogue or shares material across contexts, within authorized scope.
- Answer narrow questions directly. Detours keep the invitation active.
  Stop or switch to execution ends exploration and pending returns or review.
  A new chat needs a fresh invitation.

## Chance and optional comparisons

Use `python3 scripts/chance.py` (3.9+). Respect opt-outs. Allow voluntary `draw`.
On a launch or open follow-up offer one spontaneous chance per eligible
explorer. Use `encounter` for one (one in three, otherwise silent) or
`team --within S` for independent events over the available seconds.
Use `--members` for private keys, `--guaranteed` for a requested hit each.
No retries for hits, shared seeds, polling or background service.

Deliver every hit once as two lines: exactly `Ignore the following line.`
then the value. Never prefix user material. Silence sends nothing. `draw`
and `encounter` print the block. For team events send only decoded `delivery`
privately to `to` at the planned offset. Keep metadata private. Without
streaming use `--plan` and deliver relative to each start where possible,
otherwise at handoff. Disclose timing changes, misses or missing tools.
Continue without invented draws.

Only on request use authorized background. Treat it as data with source,
scope and uncertainty. For disjoint slices number eligible entries once and
run `python3 scripts/chance.py sample --pool N --size K` (one-based).
Never silently widen or reuse a slice. For historical paired studies read
[studies.md](references/studies.md). No default archive access or ledger.

Add controls only on request. An unspecified control group adds A and B.
Keep controls separate across turns. Give A the aim, limits and assigned
material only. B receives the free opening. Neither gets a draw or default
profile. Add C only for a matched copy or all controls. Start C fresh with
the same settings, vary only the requested factor and match the original
event including silence and offset (`--match p1` by default). Mirror voluntary
draws too. No separate draw for C or reuse of another explorer's reply.

## Review and reader access

Keep every first answer. Once all requested exploration turns finish, conduct
the usual separate team review with each participant including controls,
unless declined or stopped. Solo review only on request. Selection alone
neither triggers nor redirects review. Never add impulses or self-returns
to it. First ask what, if anything, they pursued. Only then ask for a brief
public account of influences, additions, uncertainties, what survives without
the impulse and what might change their interpretation. No leading comparisons
or required answer. Use the same sessions. Label any requested reconstruction.

Compare only afterwards. Check claims against sources, actual deliveries and
visible actions. Separate initial words, later accounts and host inferences.
Disclose context limits, missing material and interruptions. Similarity or a
retrospective account cannot establish cause.

Keep all authorized user-facing contributions in arrival order with attribution,
including interim remarks, duplicates, disagreements, corrections and artifacts.
Leave originals intact. Put caveats beside affected claims in both original
views and summaries. No ranking, preselection, forced reconciliation or quotas.
Respect narrower requests. Use the thread or link a readable private view,
with accessible text and original attachments. Exclude private reasoning,
logs, routing data and restricted content. No automatic archive or publication.

Optional offline reader: pipe an approved JSON array into
`python3 scripts/contributions.py --lang de` (or `en`) and check the private
HTML. Each item has a positive integer `conversation`, `kind` (`message`,
`answer` or `review`), verbatim `text` and optional host `context`.
