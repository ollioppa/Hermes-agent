# Free Flight 3.6.1

## Decision

Keep the existing conversational core. A question about adding chairs can
keep everyone thinking about furniture. An open start lets a library ask
who feels welcome. A fixed aim lets the same library explore many paths
while keeping that question. Neither choice obliges anyone to find a solution.

The host owns the settings and the transitions. The explorer owns what to
pursue within the agreed limits. The reader decides what deserves another
look. The [runtime instructions](SKILL.md) contain the single participant
invitation. Keep its original wording, line breaks and neutral opening.
Both [Quickstart](README.md#quickstart) and the [offline guide](walkthrough.html)
must describe the same choices. The guide embeds the entire runtime text
for the host. Never give that copy to an explorer.

## Four possibilities, no prescribed order

| Moment | What is free | Boundary |
| --- | --- | --- |
| 1 · Explore | Question a premise, choose a different starting point or start without a topic. | An explicitly fixed aim survives detours. The route and result stay open. |
| 2 · Develop | Follow, defend, discard, set aside, combine or revisit an idea, even before the first answer ends. | No quota, required objection, revision or conclusion. A contribution can be an interim message. |
| 2a · Select | The reader can notice a fragment, a discarded idea or a connection nobody has stated. | Interest alone authorizes no elaboration, forwarding, persistent record or further turn. Keep all other material accessible. |
| 3 · Discuss | On request, address a chosen question with its author or bring specified people into dialogue. | Share only authorized material. A participant who has seen it can no longer be independent of it. |

The reader may return to any moment or leave the thought alone. Continuing
with the same author retains history, including later objections. Exploring
an earlier possibility is possible there. To remove the influence of prior
answers, open a fresh context with only the selected starting material.
Even a valued solution can stay behind. A summary cannot restore a session.

## Who starts the next turn?

A new solo flight starts one isolated Codex CLI session. A new team starts
two independent isolated sessions, preferably via CLI. The host can see the
current chat. Explorers receive only the agreed handoff. Check the actual
context and access for each session. If the route is unavailable, pause
and explain. Direct exploration in the current chat requires explicit
consent and has no automatic returns. Resume existing sessions on follow-up.

The optional setup in [Start](SKILL.md#start) resolves freedom, extra turns,
model and optional method timing in one interaction. Honor supplied values, host capabilities and
cancellation. No setup step for a bare trigger. Record neither permanent
preferences nor a new system of profiles. Model selection belongs to the
host. Keep model names out of the participant invitation.

A visible message, a finished turn and an ended exploration are distinct.
Within a turn, sharing an interim observation need not end the work. After
a finished turn, further activity needs a new opportunity from the host.
There is no background process.

- A new flight authorizes up to five automatic self-returns per explorer.
  The first contribution is separate. This allows six exploration turns
  for solo and twelve across a new pair. Each explorer has an independent
  limit. A stop by one leaves the other's limit unchanged.
- Return only that explorer's last completed answer verbatim to its own
  session. Preserve interim messages separately. Stop conditions take
  priority. Follow-ups do not renew the limit. An explicit zero skips the
  returns and preserves isolation. Count a requested total inclusive of
  the start only when the user asks for a total.
- Keep the ordinary team review separate. Wait for requested exploration to
  finish, then ask privately about the work already done and only afterwards
  about influences and uncertainty. Respect opt-outs. Solo review is on request,
  including a request for Phase 3.
  Never turn a reader's passing remark into a review question.
- A stop or a switch to execution cancels pending exploration and review.
  A short factual detour alone keeps the invitation active.

## When does the explorer first see “Claim vs. Evidence”?

This setting controls a single delivery per explorer. The phase numbers
refer to delivery times, independent of the four possibilities above.
The host strips routing choices from the handoff. The question, invitation
and every self-return keep their original wording.

| Choice | First exposure | What stays free of the method |
| --- | --- | --- |
| Aus (default) | Never, even for market questions | The entire flight |
| Phase 1 | Before the first answer | The invitation itself stays unchanged |
| Phase 2 | Immediately before the first exact self-return | The entire first turn |
| Phase 3 | In a separate check by the original author | All exploration and interview turns |

“Mit Claim vs. Evidence” and the German alias “mit Nicht glätten” select Phase 2 by default. A topic or a number alone
cannot activate it. With zero returns, omit Phase 2 or clarify an explicit
conflict. Never increase a limit. If a stop prevents delivery, report it.
Do not move a missed delivery to another phase.

Phase 3 includes the two interview questions unless declined. Wait for all
requested interviews before the check. Preserve the last complete contribution
or the statement the reader selected, its time window and the information
available then. Keep revisions separate. The check consumes no self-return
and creates no new exploration, interview or chance event.

The [delivery contract](references/nicht-glaetten.md) requires a separately
available method and a host that can insert context without eliciting a reply.
Check both before launch. If either is missing, pause the selected route and
explain the gap. A host's own automatic routing must never introduce the
method early. Only actual session inputs can establish when delivery occurred.

## What the experiments support

Repeated exposure to the last answer gave an explorer an opportunity to
revisit a discarded suggestion without a new substantive question. It also
made the latest answer especially prominent. The opportunity itself came
from the host. These observations cannot establish autonomous continuation.

In two exploratory runs the arguments changed substantially while the early
preference survived. Both later described an uneven comparison. A sentence
about challenging objections showed no separable benefit in these runs.
Keep the invitation unchanged. A useful defense answers a specific objection
and accepts valid limits. An early commitment can instead survive by changing
the standard of evidence whenever it is threatened. A stable conclusion alone
does not distinguish those cases. Use this distinction in evaluation, never
as a required exercise during a flight.

Earlier trials found overlaps even between independent conversations. Small
changes to names, paths, prompts and chance deliveries did not isolate their
individual effects. An ignored impulse may still matter. Keep public actions,
source checks and later accounts distinct. No private inputs or transcripts
belong in the distribution.

## Implementation boundaries

- [nicht_glaetten.py](scripts/nicht_glaetten.py) builds a separate context
  item from the installed method. It returns an empty list at inactive events
  without reading resources. The host tracks delivery across resumes. The
  helper neither starts turns nor stores state. The optional [Claim vs. Evidence 2.0](../claim-vs-evidence/DESIGN.md)
  installs separately. Include its marked core and evidence protocol. Append
  the finance module only for financial analysis, the forecast module only
  for predictions or their review, or both for a financial forecast. Exclude
  the test catalog. This selection is independent of phase and model.
  The recognized market-only 1.x entry requires explicit financial routing.
- [chance.py](scripts/chance.py) prints the marked opening and supplies
  independent local events and samples. It starts no sessions. Keep private
  keys, timing and assignments with the host. Deliver only the decoded
  two-line block. Match silence and timing as well as content for a requested
  copy. Use the [study guide](references/studies.md) only for requested
  comparisons with private historical material.
- [contributions.py](scripts/contributions.py) renders explicitly supplied
  text in arrival order with local anchors, escaped content and separate
  notes. Reject invalid input before output. Retain access to originals and
  non-text work. Keep corrections next to each affected claim. No ranking,
  automatic archive, network or session recovery. The [inline alternative](README.md#choose-what-to-follow)
  works without a helper.
- Keep the same installation for former Open Exploration users. Keep older
  links usable. See [updating](README.md#updating) for local copies.

## Acceptance and reasons to reconsider

Run `python3 -B tests/test_free_flight.py -v` from the collection root.
Check the fixed opening digest, chance and study contracts and safe rendering.
Exercise all four settings at all five events. Check the inactive route without
the method and confirm an invalid installation produces no partial payload.
Check host behavior separately using the [conversation cases](README.md#check-it-yourself).
Compare the installed text with the embedded version. Inspect both guide
openings at phone width and 1366 × 768. Verify actual session boundaries,
selected model and delivery before claiming a live isolated run.

Revisit coordination if an available side observation repeatedly fails to
reach the reader or selection alone causes work. Reconsider the core if an
explicitly required independent restart or continuation cannot be supported
with existing session and handoff primitives. More rounds, an unchanged
opinion or a longer answer alone do not justify a rebuild.

## Host references

- [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Codex skills](https://developers.openai.com/codex/skills/) and [subagents](https://developers.openai.com/codex/subagents/)
- [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills) and [delegation](https://hermesagent.com/docs/user-guide/features/delegation)
