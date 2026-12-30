# Optional „Nicht glätten“

Treat this as a timing choice for a new flight. Use the same setting for
each explorer unless the user assigns variants. Keep controls as assigned.
The method concerns the analysis, never the interview or which idea to pursue.

## Setup

In the existing grouped menu ask **Ab wann soll „Nicht glätten“ gelten?**
Offer Aus (Standard), Phase 1 (ab der ersten Antwort), Phase 2 (ab der
ersten Rückgabe), Phase 3 (Interview und anschließende Prüfung).
Honor explicit timing and interview opt-outs. A direct “Fliegt frei mit
Nicht glätten ab Phase 1” starts without the menu. Strip routing choices
from the handoff while preserving the original question verbatim.

With Aus do nothing. Never let a host-side market trigger preload the method
in an isolated session. For an opt-in resolve the installed `nicht-glaetten`
method and its applicable references on the host. Keep one version for the whole flight. Check
delivery support before launch. If unavailable, explain the missing dependency and clarify
the affected choice. Never silently change timing, replace the method or
copy a previous market case. For non-market tasks apply only the general
evidence rules and relevant references. Keep examples separate from evidence.

## Delivery per session

| Selection | Deliver the method exactly once | Other turns |
| --- | --- | --- |
| 1 | Before the opening turn | Let the same context persist. |
| 2 | After a complete free first answer, immediately before its first exact return | Keep the entire opening free of method text and hints. |
| 3 | After exploration and the two interview replies, or after exploration if the interview was declined | Keep all earlier turns free of method text and hints. |

Preserve the chosen model, aim, isolation, chance rules and return limits.
Check stop conditions before each step. If an explorer stops before delivery,
skip it and report that the method was not applied. Never backfill a missed
phase. An existing session cannot retroactively have a free first answer.
Keep a record of actual delivery per session to avoid repeats on resume.

For the Codex CLI use the app server's separate context delivery. With
the installed method directory on the host, get the JSON items using
`python3 scripts/nicht_glaetten.py --phase 2 --at first-return --root PATH`.
Use the selected phase and actual event (`start`, `first-return`,
`later-return`, `interview`, `audit`). Empty array means no delivery.
For a nonempty array call `thread/inject_items` on that same, idle thread
with its private threadId and these items. Await success, then start the
normal turn. If using another supported route, supply the same separate
context without generating a response. If only resource reads are available,
assemble the equivalent method message from the installed resources.
Check the recorded inputs, including placement and exact return text.
Never annotate an answer, add an exploration turn or draw another impulse.
If exact delivery fails, pause that route and report the gap.

## Separate check for Phase 3

Keep the last complete exploration contribution before any review. Once all
requested interviews finish, ask its author in the original session for one
check of that contribution, or of the user's chosen statement. For example:

> Prüfe deinen letzten Erkundungsbeitrag zur ursprünglichen Frage mit „Nicht
> glätten“. Was trägt, was änderst du und was bleibt offen? Behalte das
> damalige Zeitfenster und den damaligen Informationsstand bei. Weise
> spätere Informationen getrennt aus. Du entscheidest über das Urteil.

Keep the check separate from the interview. Never send another explorer's
answer, the host's preferred verdict or a summary in place of the original.
No automatic return, chance event or second interview follows this check.
Report the timing actually used, preserve all original contributions and
distinguish a revised conclusion from its initial evidence.
