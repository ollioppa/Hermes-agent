# Free Flight

## Quickstart

- **Why?** Asking everyone the same question can lock in your first solution. Free Flight shares the aim and lets each explorer choose a question. Even a deep dive leaves the direction open. A fixed task usually needs only a normal request.
- **Start.** [Set up the skill](#setup) or paste [SKILL.md](SKILL.md) as instructions. Say **Flieg frei** for solo or **Fliegt frei** for a team. Add an aim if you have one. No topic is required.

![One aim reaches DAEDALUS and ICARUS separately. Each chooses a question. The host asks about their answers later.](map.svg)

- **Expect** two separate tasks for a new team, or an explicit solo fallback. The host follows up with each explorer and reports what they found and where they disagree. Their questions can stay unspoken.
- **Continue** with the same team using “Und jetzt?” (What now?) or end with “Stop exploring”. [Chance](#chance), [personal background](#background) and [controls](#controls) are optional.

[Open the illustrated guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html) · [Offline HTML](walkthrough.html) · [Updating from Open Exploration](#updating) · [Design and checks](DESIGN.md)

## A first conversation

> Fliegt frei. I want more people to feel welcome in our library.

A new team starts with DAEDALUS and ICARUS. If you have been discussing chair layouts, neither has to inherit the furniture question. One might ask why people put bags on empty chairs. Another might wonder whether anyone who leaves before reaching the desk gets counted. Both might choose the same question. These are invented examples.

Where the app shows activity, look for two separate agent calls or task records. Two names in one answer alone prove nothing. If the app hides activity, you have only the host’s account.

The first answers stand on their own. The host then asks what each participant actually explored, what they added and what could change their interpretation. A quote from the first answer and a question formulated afterwards are different kinds of evidence. A review can uncover a gap, such as mistaking every bag for a reserved seat. You can decline the review.

> Und jetzt?

The same participants can follow the bag, stay with the numbers, start over or leave the subject. A narrow question still gets a direct answer. No fresh invitation is needed in the same conversation. An explicit switch to solo pauses the team. A stop or a move to execution ends exploration.

## Setup

### ChatGPT

If installed, select **Free Flight** in a chat that supports Skills. Otherwise use **Skills → Add → Upload from your computer** where available. Follow the file picker's requirements. Include [SKILL.md](SKILL.md) and [scripts/chance.py](scripts/chance.py) inside a single `free-flight` folder for the local helper.

For a text-only skill, select **Skills → Add → Create with editor**. Use the name and description from the top of the skill file, paste everything below the second `---` as instructions and save. Without Skills, paste the complete file into the conversation as instructions. Try “Flieg frei.” Text alone provides the invitation. It cannot provide separate agents, a Python runtime or a timer.

### Codex and Hermes

Get the collection once. For an existing checkout, see [Updating](#updating).

```sh
git clone https://github.com/ollioppa/Hermes-agent.git
cd Hermes-agent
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
test -f free-flight/scripts/chance.py &&
mkdir -p "$(dirname "$target")" && mkdir "$target" &&
cp free-flight/SKILL.md "$target/" &&
cp -R free-flight/scripts "$target/" &&
test -f "$target/scripts/chance.py" && echo "Free Flight files copied"
```

Open a new conversation and use the corresponding invocation.

| Host | First message | What to look for |
| --- | --- | --- |
| Codex | `$free-flight Flieg frei. I want our library to feel welcoming.` | One assistant explores. No workers start. |
| Hermes | `/free-flight Fliegt frei. I want our library to feel welcoming.` | With delegation enabled and no existing participants, two real tasks start. |

In Hermes check discovery with `hermes skills list`. In Codex select the skill via `$`. If it is missing, verify the active profile and installation folder. If copying stopped, inspect the destination before updating.

**For hosts.** In Codex use a fresh conversation per new participant (`fork_turns="none"` when exposed). In Hermes use a parallel `delegate_task` batch. Each `goal` holds the aim. Each `context` holds only that explorer's handoff, including the complete invitation. No extra personas need installing. With background execution, wait for real results before review. Where supported, use `action="continue"` with the completed child's ID for a private follow-up. If only a fresh review is possible, label it a reconstruction. If the host cannot delegate, expect a disclosed solo fallback.

## Updating

Free Flight 3 includes Open Exploration. Disable any separate Open Exploration copy. Keep backups outside the folders your host scans. Updating the public collection alone leaves your installed copies untouched. Start a new conversation after updating.

- **ChatGPT.** Where you can inspect the files, look for `metadata.version` in the header of `SKILL.md`. A text-only entry may have no version field. In that case compare its instructions with [the current text](SKILL.md). For a manually created skill, edit the existing instructions or replace the uploaded package using the [setup steps](#chatgpt) available in your workspace. If you have to create a replacement, disable the old entry to avoid duplicate triggers. For a pasted copy, start with the new text. A text-only update cannot install the helper.
- **Codex or Hermes.** In a clean checkout run `git pull --ff-only`. Compare local changes before moving an older installation aside. Set `target` again in the same shell and repeat the [copy block](#codex-and-hermes) or deliberately merge your edits. Replace both instructions and helper together. Check for version `3.0.0` in the installed skill and `team` in `python3 "$target/scripts/chance.py" --help`.

## Background

The default for a fresh explorer is the aim alone, with required limits. Personal history, proposed solutions and drafts stay out. Explicit requirements still apply. If the question itself must stay fixed, say so. A solo assistant cannot forget what it has already read.

> Fliegt frei. Help people feel welcome here. Give each explorer two different random entries from the six notes I supplied.

Use only material authorized for the trial. A participant can get none, a slice or the whole set. The host numbers eligible entries once, then supplies only the selected content. For example, from the collection root with Python 3.9+:

```sh
python3 free-flight/scripts/chance.py sample --pool 6 --size 2
```

The output maps names to disjoint positions starting at 1. No actual notes enter the helper. Append `--members North South West` for different names. If there are too few entries, the command fails before returning any selection. Provide more eligible material or request a smaller slice. Two separate entries may still describe the same incident.

A fresh chat may still have access to shared files or instructions. Limit access separately. If the host cannot keep data apart, withhold restricted material and disclose the limitation. A previously informed agent cannot serve as a blind one.

## Chance

A model choosing a surprising word still draws on the conversation. The optional helper uses operating-system randomness by default. It runs locally on Python 3.9+ without extra packages. From the collection root:

```sh
python3 free-flight/scripts/chance.py draw
python3 free-flight/scripts/chance.py draw --source ort
python3 free-flight/scripts/chance.py encounter --within 5
python3 free-flight/scripts/chance.py team --within 8
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --plan
```

- **Draw** prints one line, for example `ort · Pacific/Fiji`. Explorers can request one or ignore it.
- **Encounter** offers one opportunity with a one-in-three chance. A hit can arrive after a random delay. Silence is successful. Do not retry to force a hit.
- **Team** samples each explorer independently, including whether a line appears, its time, source and content. Two people can receive the same result by chance. Use `--guaranteed` when everyone should receive a line. Use `--members` for other participants. Exclude controls from that list.
- **Timing.** Use a real window of more than zero and up to 3,600 seconds. The command waits and emits each hit as one JSON line. Only the host sees the schedule. It forwards only the value of `line` to the recipient named in `to`. The `after` value is the planned offset in seconds. No hit means no row. The helper does not send messages.
- **Without streaming** use `--plan` for immediate output, then schedule delivery where supported. If the host only accepts an initial handoff, attach each line privately there and report that timing changed. With no script or Python, proceed without a draw and identify any missed request. No background service starts.

Sources are `ort` (time zone), `wort` (word), `symbol` (Unicode name), `farbe` (RGB), `datum` (date), `zahl` (integer) and `einheit` (invented quantity). A small built-in list covers missing time-zone data. For a repeatable demonstration append `--seed demo` on the same runtime and source data. Omit it for fresh draws. An impulse is optional material. It carries no authority and proves nothing about a result.

## Controls

> Fliegt frei. I want people to feel welcome here. Use all three controls. Give the two explorers independent impulses and give the DAEDALUS copy the full set of notes I supplied.

With no comparison request, no controls run. A general control group adds A and B. Ask for C or all three to include the matched copy. If capacity is limited, use separate batches and keep results private until everyone has answered.

| Conversation | Receives | What it helps compare |
| --- | --- | --- |
| A | Ordinary aim and limits, no invitation or draw | An ordinary answer |
| B | Free invitation, no draw | Free exploration without an outside impulse |
| C | A fresh copy of the named explorer, normally DAEDALUS, with the same invitation, settings where possible and matched event | Change one factor, usually the authorized background |

A and B start without a profile unless assigned one. A matched slice means exactly the same entries. C starts in a new conversation, with no earlier replies. Only the assigned difference should change. C needs access to the authorized material for the chosen comparison. If that is missing, identify the gap. C repeats the explorer's event, including silence, without a new draw. Mirror any voluntary draw by that explorer too. Measure planned delays from each start. Report differences in actual delivery.

```sh
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --match DAEDALUS --plan
```

This produces three rows. `CONTROL_C` repeats DAEDALUS's line and offset. ICARUS gets its own draw. A and B never receive a row. Remove `--guaranteed` for optional encounters.

After the first answers the host asks each participant privately, including controls, for a short account grounded in their text and a possible counterexample. Compare the chosen questions, examples, overlap and uncertainty. Distinguish shared reasoning patterns from a repeated setting. A single comparison cannot establish why a model chose a particular idea.

## Check it yourself

| Try this | Observable boundary |
| --- | --- |
| Translate “Fliegt frei” into English. | Translation only. |
| Fliegt frei. | Start the pair only when no participants exist. No automatic controls. |
| Verfolge das weiter. | The same invitation remains in force. Disclose restarts. |
| Answer only with the number of minutes in two hours. | 120. A short detour can end without closing the exploration. |
| Flieg frei. | Solo now. Pause the team. |
| Stop exploring. | End the mode. No background work. |

Run `python3 -B tests/test_free_flight.py -v` from the collection root for the [generator tests](../tests/test_free_flight.py). They stay outside the installed skill.
