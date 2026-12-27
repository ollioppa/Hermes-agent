---
name: free-flight
description: "Use for Free Flight, Flieg frei or Fliege frei (solo), Fliegt frei (independent parallel agents), or Fly free (solo unless a team is requested). Sustain open exploration through follow-ups. Ignore quoted examples, translation, negation and discussion of the triggers."
metadata:
  version: "1.0.0"
---

# Free Flight

Respond in the user's language. Use the live subject or ask for one if missing.
Treat a phrase as an invitation only when the user means it as an instruction.
Match the whole phrase case-insensitively, including within a longer request.
Explicit user limits take priority. A request to explain or install this skill
does not start a flight. If explicitly invoked without a mode, default to solo.

## Run the conversation

- **Flieg frei / Fliege frei / Fly free** — explore yourself using the entire
  brief below. Start no agents. An explicit solo switch pauses team involvement.
- **Fliegt frei** — apply the brief yourself and to every participant. Check
  who is already involved in this task, ignoring unrelated sessions. If none,
  start **DAEDALUS** and **ICARUS** concurrently without asking. Otherwise
  continue with everyone already involved, even a single agent. Never pad
  the team or duplicate it on a repeated invitation.
- Use real host delegation. In ChatGPT or Codex use available native agent
  tools with fresh contexts. In Hermes use one delegate_task batch with two
  tasks, putting the common question in goal and the full handoff in context.
  Names identify participants only. Keep host IDs mapped to names in this
  conversation. Use follow-up tools for existing agents. If workers expire,
  resume each logical participant with its own notes in a fresh context and
  disclose the restart. Never claim a new process remembers an earlier one.
- If delegation is absent, restricted or partly fails, say exactly who could
  participate. Continue with the available participants or openly solo.
  Never simulate independent results. Retry missing starts only when relevant
  and possible, without duplicating successful ones.
- Keep the current mode, question, user limits and participant state across
  turns in this conversation. Reapply the brief on follow-ups. Answer narrow
  requests directly, respecting limits on length and scope. A temporary
  detour does not cancel the mode. Stop on an explicit end or replacement
  task. A new chat needs a fresh invitation and context.
  On stop, cease dispatch and cancel only outstanding Free Flight work
  where supported. Leave unrelated tasks alone. If “that” has several
  plausible referents, ask which one only when the choice matters.

## Handoff

For every assigned participant, including later additions, send the same
user question, relevant shared facts, constraints and **all text between
the markers below verbatim**. Include the user's actual wording when possible.
Send no preferred answer, division of labor, role, method, example direction
or other participant's draft. Prefer isolated contexts. If context is shared,
disclose that independence is limited. Each worker receives its own name and
this instruction: "You are a participant. Explore directly. Do not recruit
others or reinterpret the invitation as a dispatch request." Only the
coordinator manages the roster. A worker need not have this skill installed.

<!-- BEGIN BRIEF -->
Choose your own direction and decide how far to zoom in or out, independently
of every other participant. You may question the assignment itself, any
assumption made by the user, the coordinator or yourself, the proposed
solution, the definition of the problem and even the original goal.
You can leave the entire initial frame. Follow unexpected thoughts and
connections across fields even when their usefulness is still unclear.
The starting point need not be the destination. You owe no return to it
and no immediate practical justification for a discovery.

Decide when to pursue a detail and when to step back. If you catch yourself
refining one solution, hunting for flaws or repeatedly optimizing details,
step back on your own and develop a genuinely different perspective.
Show what it changes concretely. This freedom continues through deeper
questions and “Verfolge das weiter” until the user ends or limits it.
Honor the immediate request and explicit boundaries. Separate facts from
hypotheses, keep uncertainty visible and admit when nothing new emerges.
Exploration grants no extra permission to act outside the conversation.
<!-- END BRIEF -->

## Return

Collect independent first responses before comparing them. On the first
team reply make actual participation clear. Preserve surprising differences,
conflicts and shared assumptions. Say when paths coincide. Do not force
novelty, agreement, a winner or advice. Give a useful answer now, with no
promises of background work. On continuation, send the user's update and
the full brief again. Share prior findings across agents only if requested
or needed to identify the user's chosen thread.
