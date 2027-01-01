# Free Flight 3.12.0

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

An interview can be the first place an agent voices an assumption. Comparing interviews may give the reader a question of their own. An explicit follow-up can also produce a new idea in the original session, even with no automatic returns left. Preserve who said what and when. A later idea does not show that the author had it in mind earlier. The interview itself adds no automatic returns.

The reader may return to any moment or leave the thought alone. Continuing
with the same author retains history, including later objections. Exploring
an earlier possibility is possible there. To remove the influence of prior
answers, open a fresh context with only the selected starting material.
Even a valued solution can stay behind. A summary cannot restore a session.

## Who starts the next turn?

After the preview and reply, a new solo flight starts one isolated Codex CLI session. A new team starts
two independent isolated sessions, preferably via CLI. The host can see the
current chat. Explorers receive only the agreed handoff. Check the actual
context and access for each session. If the route is unavailable, pause
and explain. Direct exploration in the current chat requires explicit
consent and has no automatic returns. Resume existing sessions on follow-up.

### Hosted Linux session lifetime

Use one [native app-server](scripts/app_server.py) per explorer with a private pipe, fresh thread, disposable writable state, empty environment list and explicit denial of model filesystem and direct network access. The controller checks the read-only sign-in mount after the initialization response, before any task input. Earlier checks can race namespace setup. It requires the initial thread settings event and checks later changes as they arrive. A repeated unchanged setting may emit no event. Bind all model input to the original ephemeral thread. Reject tool calls from other threads, outside a turn and throughout review.

Both trusted server processes can read the same existing sign-in file. A common account shares service limits and the provider sees the submitted content. This design does not protect against a malicious server binary or host. The server requires model connectivity. Ordinary worker tools cannot use that connection as a web browser. The coordinator checks public requests using the [relay](references/tools.md#hosted-linux). Do not renew a credential in the worker, copy it or recover a lost ephemeral thread by replaying a message.

Live checks on the supported Linux image used two separate process, mount and IPC namespaces, distinct temporary filesystems, a shared read-only sign-in, rejected cross-reads before and after the conversation, independent searches, HTTPS reads, sandbox calculations and retained private labels. A second pair verified exact user-message echoes with no tools. The portable CLI paths and Hermes remain available where separately configured. No new native Hermes run or credential renewal is claimed.

### Two independent limits

[Start](SKILL.md#start) exposes two values. H bounds which assumptions an explorer may leave behind. It also picks the initial feedback mode and method timing from the [five presets](README.md#choose-your-settings). R caps the number of additional opportunities per explorer. The presets are design choices. Observations from individual flights cannot establish a causal effect on creativity, rigor or distance traveled.

[The resolver](scripts/controls.py) now proposes settings and waits. The host
distinguishes a direct invitation from a mention, explanation or quoted
material. It keeps the topic outside the parser. A bare name, full preset and
a host selection with no argument each open the same preview. Gathering data,
discovery of worker capabilities, random draws, tools and delegation wait for a
separate direct reply. Do not pass an answer extracted from the initial text.

A go-ahead accepts the proposal. New instructions can change it and proceed.
A topic in question form is valid. A question about the controls, a request to
inspect them or an unresolved choice stays on hold. Cancel discards the
proposal. A follow-up during a flight uses the same session and remaining
budget. A new flight gets its own preview.

The host interprets arbitrary wording and supplies only normalized routing
clauses. The helper validates bounded choices and familiar settings phrases.
It cannot verify authorship or run an agent. The host owns the turn boundary,
consent, availability, requested method, model, tool restrictions and budget.

[The panel](references/controls.html) prepares a reply for a waiting chat.
Copying a reply never sends it. English settings use ordinary words. Existing
codes and German choices still work. In Hermes, use the same flow in text.

A visible message, a finished turn and an ended exploration are distinct.
Within a turn, sharing an interim observation need not end the work. After
a finished turn, further activity needs a new opportunity from the host.
There is no background process.

- By default a new flight authorizes up to five automatic self-returns per explorer.
  The first contribution is separate. This allows six exploration turns
  for solo and twelve across a new pair. Each explorer has an independent
  limit. A stop by one leaves the other's limit unchanged.
- Use only the last complete reply verbatim for a mirror or the literal
  `What next?` in English for H3 and H4 by default. Keep the same session. Preserve interim messages separately. Stop conditions take
  priority. Follow-ups do not renew the limit. An explicit zero skips the
  returns and preserves isolation. Count a requested total inclusive of
  the start only when the user asks for a total.
- Keep the ordinary team review separate. Wait for requested exploration to
  finish, then ask privately about the work already done and only afterwards
  about influences and uncertainty. Respect opt-outs. Solo review is on request,
  and included with preset or explicit Phase 3 unless declined.
  Never turn a reader's passing remark into a review question.
- A stop or a switch to execution cancels pending exploration and review.
  A short factual detour alone keeps the invitation active.

## When does the explorer first see “Claim vs. Evidence”?

This setting controls a single delivery per explorer. The phase numbers
refer to delivery times, independent of the four possibilities above.
The host strips routing choices from the handoff. The question, invitation
and every mirrored reply keep their original wording.

| Choice | First exposure | What stays free of the method |
| --- | --- | --- |
| Off (default) | Never, even for market questions | The entire flight |
| Phase 1 | Before the first answer | The invitation itself stays unchanged |
| Phase 2 | Immediately before the first return in either mode | The entire first turn |
| Phase 3 | In a separate check by the original author | All exploration and interview turns |

“With Claim vs. Evidence” selects Phase 2 by default. A topic or a number alone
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

- [The method helper](scripts/nicht_glaetten.py) builds a separate context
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

## Permissions and private data

The invitation and exact return are unchanged. The coordinator retains the author, trusted session ID, phase and remaining allowance outside the message. A message transported in the user role never grants permission by itself. Keep action requests out of the replay loop. [The setup instructions](README.md#keep-exploration-separate-from-action) distinguish availability of a hook from effective enforcement.

- [Provision](references/tools.md) scoped public search, public HTTPS reading and a fresh computation lab for each explorer by default, including solo, team, controls and continuations. A profile registers capabilities. It never schedules a lookup, edits an invitation or requires evidence. Keep explicit user restrictions effective even after resume. Report missing optional tools. Fail closed if isolation or a required capability cannot be verified.
- [The server](scripts/flight_tools.py) exposes only enabled calls. The trusted host mediates privacy and public destination checks. A per-profile relay binds one outstanding request to a private, expiring identifier. A vetted standalone adapter may supply the same policy. The [lab](scripts/lab.py) uses a separate restricted process and a fresh scratch area on each call. There is no host interpreter fallback. Tool descriptions change the available context even when the submitted text stays identical.
- [The guard](scripts/flight_guard.py) allows only the configured flight functions under the dedicated trusted server. Only a separate Hermes team coordinator can additionally use plain native delegation. [The template](references/flight-guard.yaml) limits delegation to one level. The host retains session identity, return accounting and authority. Rebuild stale configurations and verify effective access in both fresh and resumed contexts. Installation alone never enables a global hook.
- [Study output](references/studies.md) selects the participant fields at read time for both new and old databases. Review field contents before sharing. Only the operator receives the full ledger. Private files are created exclusively in private directories. Earlier exports and processes running as the same user need separate protection.
- The [method helper](scripts/nicht_glaetten.py) rejects linked roots, linked reference directories and linked resources. Use a reviewed installation outside worker write access. The helper cannot authenticate a package by its name.

The local suite exercised public and private field separation, export modes, existing destinations, linked resources, blocked worker requests, allowed text handoffs and rejected routing overrides. A compatibility check replayed a synthetic study from 3.6.1. Tests invoked the commands printed for the three profiles. Native host registration, hook consent and enforcement on a deployed account remain separate checks.

## Acceptance and reasons to reconsider

Run `python3 -B tests/test_free_flight.py -v` from the collection root.
Check the fixed opening digest, chance and study contracts and safe rendering.
Exercise all 55 slider combinations, early stops and conflicting choices.
Check all four method settings at all five events. Check the inactive route without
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

## Reader decisions

The English [quickstart](README.md#quickstart) serves someone ready to start a new flight. The [introduction](README.md#presentation) serves someone deciding whether opening the question is useful. The [offline guide](walkthrough.html) supports both. At 1366 × 768 and phone width, put the purpose, a small diagram and the next step together. Keep implementation details available behind that choice.

A request to improve a proposed solution can leave the question behind it unexamined. More answers can share that starting assumption. Under the [opening and handoff rules](SKILL.md) a host can leave the proposal out, keep the real limits and let each explorer choose a direction in a separate conversation. The reader sees the original contributions and can choose a fragment before any synthesis. No guarantee of novelty or agreement. Direct chat suffices when the task and desired solution are settled.

Avoid implying that this requires two personas or that authors critique each other. Preserve solo isolation by default, the explicit in-chat alternative, open or fixed aim, exact self-returns and early stops, the team interview, optional evidence timing, reader choice and the neutral opening. Keep the library case after the explanation. The operator must be able to inspect the actual handoff and distinguish a local helper from a running session.

### What readers understood

Seven blind readings used a fresh AI agent for each passage. Each saw the introduction or quickstart alone, without the example, the rest of the guide, a model answer or the prior conversation. We compared the readers’ own descriptions with the intended decisions above.

| Path | What needed repair | Passage and result |
| --- | --- | --- |
| [Introduction](README.md#presentation) | “Explorers” left the identity of the participants open. A later reader asked whether they see each other’s work. | “One or two AI agents” and “By default they never see each other’s replies” made separation explicit. A fresh reader explained why leaving out the proposal matters and who chooses from the replies. |
| [Quickstart](README.md#quickstart) | A reader could not tell whether interim ideas survive. Another was unsure which setup requires the CLI. One read a promise of different answers into the draft. | “Including interim ideas” restores visibility. The setup line separates solo CLI from the team option. The line “may question it or reach the same conclusion” allowed the last reader to describe both outcomes along with exact returns and early stopping. |

The library case now follows the purpose. A seating request can keep attention on chairs. A broader aim lets a reader return to a remark about people who leave at the door. The [selection instructions](README.md#choose-what-to-follow) keep a passing interest separate from a request to continue. [Settings](README.md#choose-your-settings), [recovery](README.md#if-a-flight-cannot-start) and the [optional check](README.md#optional-evidence-check) retain the open or fixed aim, solo exception, interview and three timings. The default H5 flight leaves the method off.

### Where the next question can come from

Both the quickstart and the introduction now allow the first useful question to emerge during the interview or later. The introduction also identifies the reader as a possible source. The [library example](README.md#choose-what-to-follow) separates counting early exits, questioning what a short visit means, and checking the view from the entrance. The last suggestion follows a reader’s question. It would be misleading to credit it to the original reply or the interview. The example is illustrative. We checked both openings at 375 and 1366 pixels and ran the numbered example. Entry 3 records the interview and entry 4 the later reply.

The host already supports this path through [selection and continuation](SKILL.md#continue-freely) and [separate interviews and attribution](SKILL.md#review-and-reader-access). Preserve the interview opt-out, same-session requirement and the distinction between expressed interest and an explicit request. An exhausted automatic allowance does not close a conversation. A stop still ends the flight.

### First visit in 3.11.0

A new English-speaking reader previously had to learn a second command and
could trigger research while trying to find the controls. Both quickstarts now
lead with the product name and a pause. The first screen explains what proceeds,
what stays on hold and what the reader will see. A first visit should work with
a topic alone as the second message. Asking for an explanation should never
supply an aim accidentally. Advanced limits are under settings. The introductory
example still leaves room for a different question during or after the interview.

#### What changed after the English walkthrough

Three independent English-language agent simulations covered first contact,
the actual Codex preview and a quickstart without the example. One asked how
the tool worked before requesting a flight. Another correctly recognized
the pause but wondered whether a topic would start the flight and whether the
follow-ups were visible. The preview now makes both explicit. A third
expected a plan after the name and a start after a question about a park.
We clarified who interviews the agents and spelled out the command-line
requirement. These were simulated readers, not a usability study with people.

The fresh Codex test held both a complete preset and a two-agent request,
cancelled cleanly and continued an explicitly in-chat exploration without
another preview. A restricted environment paused after Go when it could not
provide isolation. A separate integrated test ran a real isolated agent with
web disabled, returned its first reply exactly and stopped at its limit.
All 220 Hermes command cases held their initial settings until a later reply.
Native Hermes model delivery and consumer ChatGPT displays remain live checks.

### Command language in 3.10.0

The former English commands and [German equivalents](references/german.md)
remain supported. In 3.11.0 they prefill the preview. The opening, language
choice, evidence timing and individual budgets are unchanged.

The Hermes command tests covered 220 combinations across both languages,
solo and team, all five altitudes and all eleven ranges. Every direct start
matched the same choice made through settings. We checked the slider output,
clipboard, cancellation and reset at 320, 390, 736 and 1366 pixels. A fresh
copy in each host's folder produced the same opening bytes as 3.9.0.
These tests cover the parser and the panel. They do not measure language
recognition by a model or activation on a particular device.

### Optional capabilities in 3.9.0

New and returning readers should know what an agent can now try without having to manage a tool menu. The previous worker default blocked even a self-chosen numerical check. The new [opening](README.md#quickstart) says agents decide whether to search or calculate. [What changes in practice](README.md#what-changes-in-practice) explains the difference between a proposal and an observed run. [Setup](README.md#keep-exploration-separate-from-action) explains isolation, supported backends, opt-outs and missing access. Preserve both reading paths, interview discoveries, reader choice and the two limits. A working profile does not imply creative improvement or guarantee tool use.

The unchanged opening, both return modes and method timing were compared with the prior runtime. A separate CLI test requested a public documentation search, page read and calculation. All three calls completed. Resuming the same session preserved the exact previous answer. This was an explicit integration test, not a measure of voluntary tool use. The three generated profiles were checked for restricted and missing capabilities. The Hermes command parser was checked separately from native model delivery. Device-specific activation, macOS containers and the ChatGPT interface remain separate live checks.

### What the guide checks cover

The [source manifest](walkthrough.json) and offline guide carry seventeen files from [the public revision](https://github.com/ollioppa/Hermes-agent/tree/0e9d2188f20bdd34efe2f13af2886478f2f07219/free-flight). The reading path includes the choice of which message can go back to an author. The file hashes and passages match that revision. Recheck the snapshot whenever the source changes.

During earlier guide checks at 375 × 812 and 1366 × 768 the opening and direct quickstart each showed the benefit, diagram and next step together. We followed the links, opened the settings, searched the sources and read the guide offline with JavaScript disabled. Search and file selection need JavaScript. The earlier setup copied nine files. The 3.8.0 setup copied all twelve runtime files to fresh Codex and Hermes profiles and refused duplicate installation. The invitation matched its existing digest. We checked Phase 2 locally with the companion installed. These checks cover instructions and helper behavior. They leave native Hermes delivery and comprehension by human newcomers open.

For 3.8.0 the two sliders ran at widths of 320, 390, 510 and 736 pixels in both color schemes. The narrow layout was also exercised with H3 R7 and a Hermes command. The source picker, search and stage excerpts ran at phone and desktop widths. The older browser engine required a compatible way to clear the source list. Five isolated Codex cases covered H1 to H4 at R1 and H5 at R0. They yielded fifteen complete replies across ten resumptions. Hermes component checks compared direct and prompted settings across 110 solo and team cases. These checks leave native Hermes model delivery and the ChatGPT app's own renderer unverified.

The offline page uses content hashes for its own script and stylesheet. Regenerate those hashes and the embedded inventory after edits. The hashes restrict active page content. They do not authenticate downloads or activate host hooks.
