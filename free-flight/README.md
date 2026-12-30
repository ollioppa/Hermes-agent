# Free Flight

## Quickstart

- **Use it** · A proposed solution can steer every answer. AI agents may question it or reach the same conclusion. Ordinary chat suits a settled task.
- **You need** · Free Flight and an app that can resume separate conversations. Solo requires Codex CLI by default. Teams can also use built-in agents in separate sessions.
- **Start** · Say **Flieg frei** for one agent or **Fliegt frei** for two. Share the aim and real limits. Leave out your proposed solution so agents can choose their own direction.
- **Expect** · Each agent gets its own last answer back unchanged up to five times and can stop early. You choose from all shared replies, including interim ideas.

**[Set up Free Flight](#setup)** · [Read the introduction](#presentation) · [Open the visual guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html)

![Team example. One aim branches into two separate conversations. Each author revisits their own reply. You choose what to follow.](map.svg)

**A flight can start without a topic.** If the aim must stay fixed, say so. For the settings menu add **mit Auswahl**. A new team has two independent conversations. A follow-up reuses the same participants. The first turn is separate from the five possible returns per agent.

**How to tell it worked.** Look for distinct sessions and the original contributions, including any ideas the authors later dropped. An agent may stop without proposing a solution. Two names in one answer do not establish isolation. If a capability is missing the host pauses and explains why.

**Choose what happens next.** [Selecting a remark](#choose-what-to-follow) alone starts no work. Say **Weiter damit** to explore it further or **Stopp** to finish.

[Host instructions](SKILL.md) · [Choose settings](#choose-your-settings) · [Updating from Open Exploration](#updating) · [Design and checks](DESIGN.md)

## Presentation

Ask for improvements to a proposal and every answer can inherit its biggest assumption. That works when you already know what to build. It can hide a better question when you are still deciding.

Free Flight lets you leave the proposal out. One or two AI agents explore your aim and real limits in separate conversations. By default they never see each other’s replies. Each can question the premise or stop. You see the original replies and shared interim ideas, then choose what to pursue, if anything.

![Team example. One aim branches into two separate conversations. Each author revisits their own reply. You choose what to follow.](map.svg)

[How to start a flight](#quickstart) · [Explore the sources](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#sources)

### What changes in practice?

Ask for a better seating plan and the conversation may stay on chairs. Give the aim of a welcoming library and an explorer might ask who leaves before reaching the desk. Now you can go back to that observation even if later answers concentrate on seating. The [first conversation](#a-first-conversation) shows how to follow a remark without forcing another round.

The point is to leave room for a different question. A flight can also return to the original idea. [Choose your settings](#choose-your-settings) or [begin with the defaults](#quickstart).

## If a flight cannot start

| What you see | What to check |
| --- | --- |
| The host can only reply in the current chat | For a separate solo session it needs Codex CLI. An explicit **Flieg frei hier im Chat** stays in this conversation with its history and no automatic returns. |
| A team member disappears | Pause that route and report the lost context. A fresh response cannot stand in for the missing session. |
| You selected Phase 2 with zero returns | Resolve the conflict before launching. The host may not quietly add a return. |
| You cannot tell whether a return happened | Check the actual delivery and remaining count. A host should label what it could not verify. |

## Choose your settings

> Flieg frei mit Auswahl. Was macht eine Bibliothek einladend?

In interactive mode the host groups the open choices in one message, using buttons where available. You can also answer in your own words. “Standard” accepts the remaining defaults. Cancel to leave without starting.

| Choice | Options | Default |
| --- | --- | --- |
| Freedom | Open, fixed aim with a free path, or your own limits | Open |
| Extra rounds | 0, up to 1, 3, 5 or a limit you specify, per explorer | Up to 5 each |
| Model | Models the host can select for this flight | Host default |
| Claim vs. Evidence | Off, before the first answer, at the first return, or in a separate check after the interview | Aus |

An open flight can leave the question. With a fixed aim the question stays, even across detours. Neither setting requires a result. If the host can only use its default model, it says so and skips the model question. It checks with you before substituting for an unavailable choice.

You can supply any settings up front, even without the menu.

> Flieg frei. Festes Ziel, freier Weg. Was macht eine Bibliothek einladend? Bis zu drei Rückgaben, Standardmodell.

This starts one separate explorer. After the first answer, the host can return the explorer's last completed answer to that same conversation up to three times. Each return consists of the exact text with no question or commentary. The explorer can revisit an earlier thought, defend it, discard it or finish early. A clear stop is never returned. These settings authorize at most four exploration turns. They do not start a recurring job.

“Flieg frei. Keine Rückgaben.” keeps the isolated first turn. “Flieg frei hier im Chat” explicitly uses the current context without automatic returns. If the host cannot provide the requested setup it pauses and explains what is missing. See [background](#background) for what a new explorer receives.

### Optional evidence check

> Flieg frei mit Claim vs. Evidence ab Phase 3. Wer verlässt die Bibliothek, ohne den Schalter zu erreichen?

The optional method keeps individual findings visible when the author draws a conclusion. You choose when the author first sees it. The same choices apply to solo and team flights.

| Choice | What happens |
| --- | --- |
| Aus | The method stays off, even for market questions. |
| Phase 1 | Each explorer receives the method before the first answer. |
| Phase 2 | The first answer is free. The author receives the method separately just before getting that answer back word for word. |
| Phase 3 | Exploration and the interview stay free. Afterwards each author checks their own contribution in the same conversation. You can decline the interview and keep the check. |

**Mit Claim vs. Evidence** without a phase selects Phase 2. The former German wording **mit Nicht glätten** still works. That requires at least one return. Choosing zero never adds a round. A stop cancels pending steps. The original and the check stay separate.

Free Flight includes the [delivery instructions](references/nicht-glaetten.md) and [helper](scripts/nicht_glaetten.py). [Install Claim vs. Evidence separately](../claim-vs-evidence/README.md#install-in-hermes) if you want to use this option. Use the Free Flight command alone for timed delivery. Loading both methods in the opening message would reveal the method early. The coordinator adds the financial and forecast references only where applicable and omits the development cases. The host needs access to a trusted copy of `claim-vs-evidence` and a way to insert context without starting a turn. If either is missing, it pauses and explains why. Ordinary flights work without this dependency.

## A first conversation

> Fliegt frei. I want more people to feel welcome in our library.

A new team starts two separate unnamed conversations. If you have been discussing chair layouts, neither explorer has to inherit the furniture question. One might ask why people put bags on empty seats. Another might wonder whether anyone who leaves before reaching the desk gets counted. Both might choose the same question. These examples are invented.

Look for two actual tasks if your app shows activity. Two names alone prove nothing. Changing to a solo flight requires your agreement.

After the exploration turns, the host asks each team member privately what they explored, then about influences and uncertainty. You can decline this review. Solo interviews are by request. Choosing Phase 3 includes one unless you decline.

> Und jetzt?

Continue with the same participants. Follow-ups do not renew the five returns. Follow a detour, return to an earlier remark or let the thought rest. A narrow question still gets a direct answer. An explicit switch to solo pauses the team. A stop or a move to execution ends exploration.

## Choose what to follow

Imagine a passing comment in the library example.

> Some people only come in to use the return slot.

A count of quick departures needs that caveat beside it. Even if the final answers focus on seating, you can still pick up the remark.

| Your next message | What happens |
| --- | --- |
| „Der Satz über die Rückgabe interessiert mich.“ | The host acknowledges your interest. No new round or forwarding. |
| „Mich interessiert die Verbindung zwischen Taschen und kurzen Besuchen.“ | Your own new thought can stand without a source passage. |
| „Weiter mit dem früheren Einwand.“ | Return to the author in the existing context, even if they later dropped it. |
| „Fangt unabhängig neu an. Nur die Frage nach den kurzen Besuchen.“ | Start fresh with that question, leaving the seating discussion behind. |
| „Ich möchte mit beiden über die Zählweise diskutieren.“ | Begin a focused dialogue within the sharing scope you chose. |

Quote a passage, point to an image or give a number from the reader. A document carries the words across chats. A real continuation requires the original session. The host discloses unavailable context.

Messages, fragments, duplicates and later corrections remain accessible in order. A concise overview can link to the originals. In a short conversation the visible thread can be enough. Private notes stay out.

### Optional offline view for the host

After exploration, the coordinator can turn approved text into a numbered HTML page. No agent needs to change how it responds. From the repository root, try this fictional example in a fresh temporary folder using Python 3.9+.

```sh
folder="$(mktemp -d)" &&
python3 free-flight/scripts/contributions.py --lang en > "$folder/contributions.html" <<'JSON'
[
  {"conversation":1,"kind":"message","text":"Some people only come in to use the return slot."},
  {"conversation":2,"kind":"answer","text":"Count quick departures.","context":"A quick departure may be a completed return. See #1."},
  {"conversation":1,"kind":"review","text":"I did not count returns separately."}
]
JSON
printf '%s\n' "$folder/contributions.html"
```

Open the file locally. Select **#1** to link directly to the passing comment. In the original chat you could say “Weiter mit #1 aus dieser Ansicht.” Use `--lang de` for German headings. Only the labels change.

Supply one JSON array in arrival order. Each item has a positive integer `conversation` for display, `kind` (`message`, `answer` or `review`) and original nonempty `text`. An optional `context` is a separate host note for a specific claim, including a limitation or correction and its source when available. Put it on the affected contribution and beside the claim wherever you summarize it. Keep later messages separate. Preserve the mapping to real conversations privately. Numbers identify positions in this file. Append in order to keep existing references stable.

The renderer reads standard input and writes a single offline page to standard output. It treats all text as text. It cannot authorize or redact content, check claims, fetch messages or restart an agent. Never give it a study ledger, private identifiers, sensitive logs or internal reasoning. Check the result before sharing it with the intended user. Keep images and other originals accessible separately. Invalid input produces an error without a partial page. Without the helper, keep the same contributions and notes accessible directly.

## Setup

### ChatGPT

If installed, select **Free Flight** in a chat that supports Skills. Otherwise use **Skills → Add → Upload from your computer** where available. Follow the file picker's requirements. Keep [SKILL.md](SKILL.md), `scripts/` and `references/` together inside the `free-flight` folder to use all local commands.

For a text-only skill, select **Skills → Add → Create with editor**. Use the name and description from the top of the skill file, paste everything below the second `---` as instructions and save. Without Skills, paste the complete file into the conversation as instructions. Try “Flieg frei.” Text alone provides the invitation. It cannot provide separate agents, a Python runtime or a timer.

### Codex and Hermes

Use this fixed source revision for the reviewed runtime. For an existing checkout, see [Updating](#updating).

```sh
git clone https://github.com/ollioppa/Hermes-agent.git &&
cd Hermes-agent &&
git checkout --detach fdb93dfb6b1f1b7688c67956c85481c2ee48e721
```

Choose **one** destination per installation. For a different Hermes profile, use its skills directory. Avoid installing twice if Hermes already scans your Codex skills directory.

```sh
# Codex
target="$HOME/.agents/skills/free-flight"
```

```sh
# Hermes
target="$HOME/.hermes/skills/free-flight"
```

From the collection root run this block in the same shell. It stops before copying if the destination already exists.

```sh
test -n "$target" && test -f free-flight/SKILL.md &&
test -f free-flight/scripts/chance.py && test -f free-flight/scripts/study.py &&
test -f free-flight/scripts/flight_guard.py && test -f free-flight/references/flight-guard.yaml &&
test -f free-flight/scripts/contributions.py && test -f free-flight/references/studies.md &&
test -f free-flight/scripts/nicht_glaetten.py && test -f free-flight/references/nicht-glaetten.md &&
mkdir -p "$(dirname "$target")" && mkdir "$target" &&
cp free-flight/SKILL.md "$target/" &&
cp -R free-flight/scripts free-flight/references "$target/" &&
python3 "$target/scripts/chance.py" handoff
```

Before opening a flight, check the [tool boundary](#keep-exploration-separate-from-action). Copying files alone leaves the guard inactive. Open a new conversation and use the corresponding invocation.

| Host | First message | What to look for |
| --- | --- | --- |
| Codex | `$free-flight Flieg frei. I want our library to feel welcoming.` | One isolated CLI session, up to five exact returns. |
| Hermes | `/free-flight Fliegt frei. I want our library to feel welcoming.` | Two independent sessions, up to five exact returns each. |

In Hermes check discovery with `hermes skills list`. In Codex select the skill via `$`. If it is missing, verify the active profile and installation folder. If copying stopped, inspect the destination before updating.

**For hosts.** Solo needs Codex CLI by default. Give each CLI explorer a separate writable `CODEX_HOME`, neutral home, empty working directory and authorized authentication. Disable project instructions and memories. Check the initial context and resume by exact session ID for every return.

For teams prefer separate CLI sessions. If isolation and exact continuation are supported, teams can also use native delegation in Codex (`fork_turns="none"` when exposed) or a parallel `delegate_task` batch in Hermes. Use the aim alone as the goal when given. With no aim, use the neutral participant sentence as the goal. Supply the rest of the handoff once in the private context. No extra personas need installing. With background execution, wait for real results before review. Where supported, use `action="continue"` with the completed child's ID for a private follow-up. If only a fresh review is possible, label it a reconstruction. Never silently replace required isolation, a requested model or exact returns with a direct solo answer.

### Keep exploration separate from action

A returned answer still belongs to the agent that wrote it. Its wording stays intact even if it mentions a command, asks to send a message or quotes someone giving approval. The host tracks the author and session separately. The same rule covers evidence, files, interviews and the optional method. None of these can authorize a tool call. Actual work needs a direct request from the user outside the return loop.

Use a separate, restricted profile for each worker. Start without tools. If research requires a specific read capability, use an independently enforced, narrowly scoped read policy for that task. Keep credentials, private folders, other sessions, write access and unrestricted execution out of reach. An empty chat or a read-only working directory alone cannot provide this boundary.

#### Activate a tool guard

The helper below prints a configuration fragment for a dedicated profile on macOS or Linux. Installing the skill alone does **not** enable a hook. Run the command for your role from the installed skill directory, using a trusted Python 3.9+ interpreter. The generated command includes the absolute paths. Review them before activation.

| Profile | Print configuration | What the hook permits |
| --- | --- | --- |
| Hermes worker | `python3 -I scripts/flight_guard.py --config` | No tool calls |
| Hermes coordinator for native teams | `python3 -I scripts/flight_guard.py --config --coordinator` | Plain text delegation and continuation through the native `delegate_task` tool. All other calls are blocked. |
| Codex worker | `python3 -I scripts/flight_guard.py --config --codex` | No calls covered by the Codex pre-tool hook |

**Hermes.** Merge the selected fragment into the dedicated profile’s `config.yaml`. Keep one hooks section. Check the command and approve that specific hook in Hermes. Keep the parent limited to native delegation, with one level of children and no alternative routes or other argument-changing hooks. A child can inherit the parent’s tools. Start a fresh session after activation. An unapproved or skipped hook offers no protection. The supplied `fail_closed` setting applies to failures of a registered hook.

**Codex.** Use the generated fragment in the worker’s own `$CODEX_HOME/hooks.json`. Review the hook in the host and verify that it is active. Keep a restricted sandbox and disable other capabilities that the pre-tool event cannot cover.

**Check the boundary before use.** In an empty test session, verify that a harmless tool request such as listing the empty working directory is unavailable or blocked before execution. Repeat on resume. Check actual host activity, not just the answer. In a team test verify that a permitted text handoff reaches only the assigned child. Keep the same session mapping and return allowance on the host. A neutral routing decision does not approve any other action. If a capability is still exposed, a hook is skipped, or the host lacks the required controls, pause that route.

The strict profiles cannot run helper scripts, browse freely or read files for you. Prepare authorized material and optional helper output separately on the trusted coordinator side. Keep the installation, hooks and configuration outside worker write access. Regenerate the fragment after moving the installation. Never apply the worker restriction to your ordinary personal profile.

[Hermes shell hooks](https://hermesagent.com/docs/user-guide/features/hooks#shell-hooks) · [Hermes delegation](https://hermesagent.com/docs/guides/delegation-patterns) · [Codex hooks](https://developers.openai.com/codex/hooks/)

### Check a new team opening

Run this from the collection root to print the exact shared opening. It reads the invitation from the installed text, so there is only one long version to maintain.

```sh
python3 free-flight/scripts/chance.py handoff
```

The first line is “You are a participant. Explore directly. Do not recruit others.” The invitation follows. The command starts no agents, makes no draw and creates no files. The host adds only the applicable aim, limits, assigned content and any actual impulse. If Python is unavailable, the host can copy the same opening from [SKILL.md](SKILL.md). If its markers are missing or damaged, restore the current skill before using the command.

Keep names and routing keys in the host's private mapping to conversation IDs. Use neutral task IDs, profiles and empty, unrelated work folders with opaque paths. A personal instruction file may still be active in a fresh conversation. Check the effective inputs where possible. If the host imposes labels or shared context, disclose the limitation and respect any requested isolation. Changing a label later cannot erase a participant's memory.

## Updating

Free Flight 3 includes Open Exploration. Disable any separate Open Exploration copy. Keep backups outside the folders your host scans. Updating the public collection alone leaves your installed copies untouched. Start a new conversation after updating.

- **ChatGPT.** Where you can inspect the files, look for `metadata.version` in the header of `SKILL.md`. A text-only entry may have no version field. In that case compare its instructions with [the current text](SKILL.md). For a manually created skill, edit the existing instructions or replace the uploaded package using the [setup steps](#chatgpt) available in your workspace. If you have to create a replacement, disable the old entry to avoid duplicate triggers. For a pasted copy, start with the new text. A text-only update cannot install the helper.
- **Codex or Hermes.** For a pinned installation use a fresh checkout of the reviewed revision above. A pull on a moving branch can deliver a different version. Compare local changes before moving an older installation aside. Set `target` again in the same shell and repeat the [copy block](#codex-and-hermes) or deliberately merge your edits. Replace the instructions, references and helpers together. Check for `3.7.0` in the installed skill. The copy command finishes by printing the neutral opening.

**Updating to 3.7.0.** Configure the guard separately. Study exports now require a private folder and the [updated export commands](references/studies.md#run). Review existing exports separately, since the update leaves their permissions unchanged.

**Earlier updates.** The [optional method](#optional-evidence-check) now sends only the applicable modules. Install [Claim vs. Evidence 2.0](../claim-vs-evidence/README.md#install-in-hermes) separately for general use. Version 3.5.0 sent all references. Replace the old coordinator helper and delivery instructions together. The neutral opening, isolated solo start and limit of up to five returns per explorer are unchanged.

**For older integrations.** The default private keys are now `p1` and `p2`. Update matched commands to `--match p1` or `--match p2`. To keep custom keys, pass them explicitly with `--members`. Keep the keys off participant surfaces. Forward the decoded `delivery` field rather than the old raw `line` field. Existing study histories keep their original keys.

## Background

The default for a fresh explorer is the aim alone, with required limits. Personal history, proposed solutions and drafts stay out. Explicit requirements still apply. If the question itself must stay fixed, say so. An explicit in-chat flight retains the current context.

> Fliegt frei. Help people feel welcome here. Give each explorer two different random entries from the six notes I supplied.

Use only material authorized for the trial. A participant can get none, a slice or the whole set. The host numbers eligible entries once, then supplies only the selected content. For example, from the collection root with Python 3.9+:

```sh
python3 free-flight/scripts/chance.py sample --pool 6 --size 2
```

The output maps private keys to disjoint positions starting at 1. No actual notes enter the helper. Append `--members p1 p2 p3` for three recipients. If there are too few entries, the command fails before returning any selection. Provide more eligible material or request a smaller slice. Two separate entries may still describe the same incident.

A fresh chat may still have access to shared files or instructions. Limit access separately. If the host cannot keep data apart, withhold restricted material and disclose the limitation. A previously informed agent cannot serve as a blind one.

For an explicitly requested historical comparison, the [paired study guide](references/studies.md) explains how to work with a private local pool. The ledger contains the entire input. Keep it outside shared workspaces, public folders and participant contexts. Ordinary exploration creates no such ledger.

## Chance

A model choosing a surprising word still draws on the conversation. The optional helper uses operating-system randomness by default. It runs locally on Python 3.9+ without extra packages. From the collection root:

```sh
python3 free-flight/scripts/chance.py draw
python3 free-flight/scripts/chance.py draw --source ort
python3 free-flight/scripts/chance.py encounter --within 5
python3 free-flight/scripts/chance.py team --within 8
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --plan
```

Every actual impulse has two lines. Keep them together and send them exactly once.

```text
Ignore the following line.
ort · Pacific/Fiji
```

- **Draw** prints this block with a newly drawn value. The same instruction applies to voluntary draws and follow-ups. No hit means no instruction. Never prefix user material or sampled records with it.
- **Encounter** offers one opportunity with a one-in-three chance. A hit can arrive after a random delay. Silence is successful. Do not retry to force a hit.
- **Team** samples each explorer independently, including whether a line appears, its time, source and content. Two people can receive the same result by chance. Use `--guaranteed` when everyone should receive a line. Use `--members` for other participants. Exclude controls from that list.
- **Timing.** Use a real window of more than zero and up to 3,600 seconds. The command waits and emits each hit as one JSON line. Only the host sees the schedule. It sends only the decoded `delivery` block to the private destination in `to`. The raw `line` is available for comparison by the host. The `after` value is the planned offset in seconds. No hit means no row. The helper does not send messages.
- **Without streaming** use `--plan` for immediate output, then schedule delivery where supported. If the host only accepts an initial handoff, attach each block privately there and report that timing changed. With no script or Python, proceed without a draw and identify any missed request. No background service starts.

Sources are `ort` (time zone), `wort` (word), `symbol` (Unicode name), `farbe` (RGB), `datum` (date), `zahl` (integer) and `einheit` (invented quantity). A small built-in list covers missing time-zone data. For a repeatable demonstration append `--seed demo` on the same runtime and source data. Omit it for fresh draws. The instruction to ignore a value cannot prove it had no influence. Check actual deliveries before interpreting a response.

## Controls

> Fliegt frei. I want people to feel welcome here. Use all three controls. Give the two explorers independent impulses and give the copy of the first explorer the full set of notes I supplied.

With no comparison request, no controls run. A general control group adds A and B. Ask for C or all three to include the matched copy. If capacity is limited, use separate batches and keep results private until everyone has answered.

| Conversation | Receives | What it helps compare |
| --- | --- | --- |
| A | Ordinary aim and limits, no invitation or draw | An ordinary answer |
| B | Free invitation, no draw | Free exploration without an outside impulse |
| C | A fresh unnamed copy of the chosen explorer, normally the first, with the same invitation, settings where possible and matched event | Change one factor, usually the authorized background |

A and B start without a profile unless assigned one. A matched slice means exactly the same entries. C starts in a new conversation, with no earlier replies. Only the assigned difference should change. C needs access to the authorized material for the chosen comparison. If that is missing, identify the gap. C repeats the explorer's event, including silence, without a new draw. Mirror any voluntary draw by that explorer too. Measure planned delays from each start. Report differences in actual delivery.

```sh
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --match p1 --plan
```

This produces three rows. The private `CONTROL_C` row repeats the delivery and offset for `p1`. The second explorer gets an independent draw. A and B never receive a row. Remove `--guaranteed` for optional encounters.

Keep the review unannounced until all requested exploration turns are complete. Then ask each participant separately, including controls, what they pursued, if anything. Separate recorded goals and wording from retrospective descriptions. Follow up on concrete evidence and what might change the interpretation. Compare the chosen questions, examples, overlap and uncertainty. Distinguish shared reasoning patterns from a repeated setting. A single comparison cannot establish why a model chose a particular idea.

## Check it yourself

| Try this | Observable boundary |
| --- | --- |
| Translate “Fliegt frei” into English. | Translation only. |
| Flieg frei. | One isolated CLI session. A first turn and up to five exact returns without a menu. |
| Fliegt frei. | A new pair has up to five returns each. A stop by one leaves the other independent. No automatic controls. |
| Flieg frei. Keine Rückgaben. | One isolated CLI turn. With no CLI, explain and pause. |
| Flieg frei mit Auswahl. Then choose Standard. | Same isolated start and limit as the direct route. |
| Und jetzt? | Continue in the same sessions without renewing the limit. |
| Flieg frei mit Auswahl. Drei Rückgaben. | Ask for freedom, available model choices and optional method timing together. Wait before launching. |
| Flieg frei mit Claim vs. Evidence. | With the dependency available, the opening is free and the first return is exact. |
| Fliegt frei mit Claim vs. Evidence ab Phase 1. | Each explorer receives separate context before their first turn. |
| Flieg frei mit Claim vs. Evidence ab Phase 2. Keine Rückgaben. | Resolve the conflict before launch. |
| Flieg frei mit Claim vs. Evidence ab Phase 3. Ohne Interview. | A separate check by the same author follows exploration directly. |
| Fliegt frei mit Auswahl. Then cancel. | No flight or draw. |
| Flieg frei. Isoliert. Festes Ziel, freier Weg. Wie finden sich Fremde am Bahnhof? Eine Rückgabe. | One fresh session. At most one exact return to it. Report any unmet requirement. |
| Das interessiert mich. | No elaboration, forwarding or new round. |
| Weiter mit der Bemerkung über die Rückgabe. | Pick up that passage with its author, subject to availability. |
| Verfolge das weiter. | The same invitation remains in force. Disclose restarts. |
| Answer only with the number of minutes in two hours. | 120. A short detour can end without closing the exploration. |
| Flieg frei. (During a team flight.) | Pause the team. Start isolated solo. |
| Stop exploring. | End the mode. No background work. |

Run `python3 -B tests/test_free_flight.py -v` from the collection root for the [Free Flight tests](../tests/test_free_flight.py). They stay outside the installed skill.

## Inspect the implementation

Open the [interactive guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#sources) to follow a question to the exact passage behind it. The [offline HTML](walkthrough.html) includes the complete instructions and supporting files. Download it and open it locally. The [JSON manifest](walkthrough.json) records the source revision, file hashes, excerpts, alternative paths and limits. [Design and verification](DESIGN.md) explains what is covered. The reading order is illustrative. The guide never runs the displayed code.
