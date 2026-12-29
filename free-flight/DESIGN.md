# Free Flight 3.3.0

## Reader and decision

For a newcomer whose first proposal has become the default and for returning
users of Open Exploration. Hand two assistants the same proposed solution
and both can spend the conversation improving it. The user must reopen the
question. Free Flight hands each explorer the underlying aim instead. The
questions and cases they choose can become visible in their answers and in
a separate conversation afterwards. A settled task usually needs a direct
request. The invitation continues through detours. Keeping a question is
allowed. Independent starts cannot guarantee diverse results.

The English GitHub [Quickstart](README.md#quickstart) and the self-contained
[walkthrough](walkthrough.html) both need this reason before any example,
a small map, immediate action and recognizable participation. Preserve direct
access to setup, the two German triggers, no-topic use, continuing an existing
team, the option to stop, and migration. Check the two openings separately at
1366 × 768 and phone width. The diagram is illustrative. A question need never
be articulated. The guide must not turn a comparison into normal overhead.

## Current contract

One long invitation remains canonical in [SKILL.md](SKILL.md). The host
can print its participant opening with `python3 scripts/chance.py handoff`
from this directory. The command reads the marked text and fails on missing,
duplicated, empty or reversed markers. The website embeds the same skill
for copying by a coordinator. Keep setup and comparison instructions out
of the participant opening. A question may never arise. A participant can
also set a rule, pursue an interest, stop, or leave no result.

- Start two independent unnamed conversations on the plural trigger. Use
  a fresh neutral profile and opaque separate working paths where supported.
  The host maps private keys to real conversation IDs. A required task ID
  must not describe a character, topic, study arm or expected result. The
  helper never creates agents, changes login settings or isolates files.
  Disclose inherited context and stop if required isolation is unavailable.
- The default private keys are `p1` and `p2` for team draws, sampling and
  new paired studies. Use explicit `--members` for custom routing keys.
  Match the first with `--match p1`. Copy the offset, silence and entire
  delivery for the selected match. Older ledgers are read as recorded.
- The only participant-facing impulse is the two-line block with
  `Ignore the following line.` directly above its value, including any
  category. Timed events expose this as `delivery`. Keep `to`, `after`
  and the raw `line` with the host. A silent draw produces no block.
  Never add the prefix to a user brief, background material or study records.
- Use [paired studies](references/studies.md) only on request. The private
  SQLite history stays with the coordinator. Never ship records, notes,
  credentials, conversation identifiers, local paths or trial artifacts.
- Keep the follow-up unannounced until all first replies are in. Preserve
  each original. Ask about any guiding question, goal or interest before
  discussing influences. Separate public actions, quotations, later accounts
  and the host's interpretation. A snapshot with no reply can miss activity.
  Continue the same participants unless the user requests fresh ones.

## Reader choice in 3.3.0

The user decides what deserves another look. [SKILL.md](SKILL.md) owns the
coordinator instructions, including the no-tool path. Five decisions govern
the presentation. They add no assignment to the explorer.

1. Keep the 3.2.0 participant opening byte-for-byte, including its initial
   line and line breaks. Never pass presentation rules to an explorer.
   No activity quotas, new roles, new interviews or logging obligations.
2. Keep every available contribution intended for this user in arrival order.
   A later answer cannot supersede a message. Preserve fragments, duplicates,
   opposing accounts, artifacts and subsequent clarifications. A short
   overview can point to originals. The thread itself can serve this purpose.
   Honor a narrower user request. Identify missing or inaccessible material.
3. Put a correction or caveat beside the claim it changes. Check the source
   when a claim rests on it. Quote the original faithfully and add a separate
   attributed note. Keep the qualification in any summary of that claim too.
4. Never score, preselect, demote or rank ideas for interest. A passing
   remark is enough. An unexpressed idea cannot be recovered by inference.
   Distinguish later discoveries from earlier observations and avoid claims
   of completeness beyond the available, authorized material.
5. The reader can reopen any passage, even from a previous round. Resolve a
   quote, image or view-specific number using the coordinator's private
   association with the original author. Preserve other contexts and control
   boundaries. Clarify only ambiguity. Disclose unavailable context and
   distinguish a fresh continuation. Never start another round on its own.

A previous comparison showed why these cases differ. A remark disappeared
from a final answer although it was already available. A measurement detail
changed the scope of a claim. A new question first appeared on returning to
the remark. Keeping the record helps with the first, source checking helps
with the second, and only the reader can choose to pursue the third.

[contributions.py](scripts/contributions.py) renders only explicitly supplied
text after the flight. Its list order supplies local anchors. It does not read
the study database, contact agents or infer significance. Validate the entire
input before emitting HTML. Escape text, reject duplicate or unknown fields,
keep host notes distinct, and render without scripts, network or storage.
The coordinator controls consent, provenance and access, checks every note
and preserves non-text attachments. Text fields are not a privacy filter.
Use [the inline alternative](README.md#choose-what-to-follow) on limited hosts.
Native message retention and resuming conversations depend on the host.

## Evidence behind the 3.2.0 invitation

Two exploratory series compared three invitation variants with two inputs
each. The repeat removed participant labels and descriptive paths together.
The earlier character motifs did not recur in the same form. Two unnamed
participants used different procedures to reach the same mathematical example.
The short version showed no clear advantage in diversity. We kept the long
version and relaxed only the wording about having a question. The exact
revised wording has not been tested for a causal effect.

In these twelve examples, the four openings with the earlier optional wording
led to visible use of the input. The eight with an explicit instruction to
ignore it did not show a direct use. Absence of visible use does not establish
absence of influence. The trials were small and changed multiple factors.
Neither independent contexts nor the choice of prompt guarantees diversity.

## Decisions and sources

The maintainer's PARALLAX trials compared different question wording, a bare
aim, different backgrounds, separately drawn encounters and a matched pair.
Several replies repeated a search procedure when the request asked for one.
In an aim-only trial the participants described situations instead. Similar
examples occurred even in separate conversations. These observations informed
the handoff. They cannot establish that a specific word caused an answer or
that any condition improves creativity. No personal inputs or transcripts ship.

- [SKILL.md](SKILL.md) owns the invitation, routing, context boundaries,
  continuity and review. Only the host sees the comparison plan. A solo
  assistant cannot unsee a conversation. A fresh worker may still share
  instructions and tools. Learners can compare access, delivery and visible
  replies without assuming knowledge of internal reasoning.
- [chance.py](scripts/chance.py) chooses independent events and positions
  by operating-system randomness. It neither contacts agents nor reads user
  files. One optional opportunity can pass silently. Repeated draws to obtain
  a desired outcome would defeat that design. The sources are finite.
- A and B compare normal and free use. C deliberately repeats one explorer's
  chance event so its assigned background can vary. A repeated event is a
  design choice. It does not duplicate the original agent's internal state.
  No automatic reading of archives. No default controls or recurring tasks.
- Free Flight remains the only installation. Earlier Open Exploration links
  route here. Existing local copies need a manual update.

## Host references

- [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Codex skill discovery](https://developers.openai.com/codex/skills/) and [subagents](https://developers.openai.com/codex/subagents/)
- [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills) and [delegation](https://hermesagent.com/docs/user-guide/features/delegation)

## Verification

Run `python3 -B tests/test_free_flight.py -v` from the collection root.
The suite checks the participant opening, CLI compatibility, silent and
matched events, delivery formatting, separate samples, private study access
and invalid inputs. It also checks the fixed opening digest, unranked
ordering, escaped fragments, duplicates, note placement and rejection of
invalid contributions. Verify the copied opening in each installed host, the
embedded instructions and the narrow and desktop versions of both guides.
Check actual session boundaries before calling a deployment isolated.
A local helper test alone cannot establish delegation or hidden context.

## Earlier checks for 3.0

- Two coordinators read the instructions without the design discussion. In
  one run a proposed newsletter stayed out of both handoffs. The explorers
  independently built their stories around a reason to meet again. The
  questions were free to differ and their answers still overlapped.
- A second run used six invented workshop details. Two explorers each got
  two disjoint entries. A and B received no background or draw. C received
  all six and the same color and planned delay as its counterpart. Five fresh
  conversations were run in batches. All five original replies preceded
  private follow-ups with the same participants. One person described the
  invitation as an impulse despite receiving no draw. This is why the host
  checks actual delivery before interpreting a retrospective answer.
- The agents confirmed receipt before their answers. The test did not
  measure exact message latency or prove that shared tools were inaccessible.
  A separate text-only exercise covered unavailable agents and Python, a
  continuation and a stop. A single assistant cannot erase visible history.
- New readers tried each opening separately. Their questions prompted
  clearer task indicators, update steps and an explanation of what C receives.
  Fresh readers then identified the independent tasks and matched event.
  Browser checks covered the old entry, navigation, embedded instructions
  and rendered Markdown at 375 and 1366 pixels.
- [Seven automated tests](../tests/test_free_flight.py) cover old and new
  command forms, independent events, matched silence and hits, record
  selection and errors. The installed Codex CLI discovered the skill in
  an isolated test profile. The Hermes layout and helper ran locally.
  Delegation was exercised in the available agent host. No native Hermes
  session or separate ChatGPT upload interface was tested.
