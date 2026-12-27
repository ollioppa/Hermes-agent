# Free Flight

## Quickstart

- **Why?** Follow-ups can turn the first idea into a plan you never chose. Free Flight keeps the question open as you go deeper. For a fixed task, an ordinary request is enough.
- **Start** with [setup](#setup) or paste [SKILL.md](SKILL.md) as instructions. Say **Flieg frei** for solo or **Fliegt frei** for a team, with or without a topic.
- **Then ask “Und jetzt?”** Stay, switch fields or leave reality in imagination. You need no reminder to reopen the goal. [Chance](#chance) is optional.

![The same question can stay with one assistant or reach DAEDALUS and ICARUS separately.](map.svg)

- **Check participation.** A new team receives the same context without assigned angles. Look for actual agent calls or a clear solo fallback. Existing participants continue. A factual detour keeps the mode. “Stop exploring” ends it.

[Open the illustrated guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html) · [Offline HTML](walkthrough.html) · [Updating from Open Exploration](#updating) · [Design and checks](DESIGN.md)

## A first conversation

Suppose you have spent twenty minutes fitting more chairs into a library.

> Fliegt frei.

One agent might stay with the floor plan. Another might wonder why a reader leaves a bag on an empty chair. A bag could be saving a seat, or there might be nowhere else to put it. Assigning both agents different seating layouts in advance would already have settled what kind of answer to look for.

> Und jetzt?

Someone could stay with the bag. No new invitation, topic change or finding is due. These are invented possibilities. Your conversation can go anywhere.

## Setup

### ChatGPT

In a workspace with Skills, select **Free Flight** if installed. For a text-only installation use **Skills → Add → Create with editor**. Take the name and description from the top of [SKILL.md](SKILL.md) and paste everything below the second `---` as instructions. Save and select it. For the tool as well, use **Skills → Add → Upload from your computer** where available and follow the file picker’s format requirements. Include `SKILL.md` and [scripts/chance.py](scripts/chance.py) in a single `free-flight` folder. Without Skills, paste the complete skill as instructions for that chat. Text alone supplies the invitation. Running the generator also needs the script and Python access.

### Codex and Hermes

From a parent directory, get the collection once. For an existing checkout, enter its root and use the [update notes](#updating).

```sh
git clone https://github.com/ollioppa/Hermes-agent.git
cd Hermes-agent
```

Choose **one** destination. These are the personal Codex and default Hermes locations. For another Hermes profile use its skills directory.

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
| Codex | `$free-flight Flieg frei. How could a library seat more readers?` | One assistant explores. No workers start. |
| Hermes | `/free-flight Fliegt frei. How could a library seat more readers?` | With delegation enabled and no existing participants, one parallel batch contains two tasks. |

Hermes can use `hermes skills list` to check discovery. The coordinator supplies the same user wording in each task’s `goal`, with the complete invitation, context, name and limits in `context`. DAEDALUS and ICARUS are participant names. No separate personas need installing. Without delegation, expect a clear solo response. If the wrong skill answers, check the selected profile, folder and duplicate copies. If the copy stopped, inspect the target before updating.

## Updating

Free Flight 2 includes Open Exploration. Keep a backup of local edits **outside** the folders your host scans. Disable any installed Open Exploration copy. Updating the public collection alone leaves existing local installations untouched. For a clean Git checkout use `git pull --ff-only`, then compare your installed files. Move an old Free Flight folder outside the scan path before using the fresh copy block, or merge local changes deliberately. Select the unified entry in a new session.

## Chance

A model choosing a surprising word still draws on the conversation. This helper samples outside it using the operating system's random source by default. It runs locally on Python 3.9+ with no extra packages. From the collection root:

```sh
python3 free-flight/scripts/chance.py draw
python3 free-flight/scripts/chance.py draw --source ort
python3 free-flight/scripts/chance.py encounter
```

- **Draw** prints one line, for example `ort · Pacific/Fiji`. Source and content are random unless you pick the source. Anyone can ask for a draw, use it or let it pass.
- **Encounter** is a single opportunity. On each call the chance of a line is one in three. The other two thirds end successfully with no output. There is no need to retry.
- **Timing** belongs to the host. A host that can deliver during an active turn may run `python3 free-flight/scripts/chance.py encounter --within 5`. On a hit the process waits a random fraction of five seconds. The command blocks its caller. The invitation asks the host to try an encounter when an opportunity exists, such as a handoff or an open follow-up. A text-only host cannot run it. Installing the skill starts no timer.
- **No Python or script access?** Continue freely. A person can run the command separately and paste the line. An unavailable tool is different from a successful silent encounter.

Available sources are `ort` (time zone), `wort` (English word), `symbol` (Unicode name), `farbe` (RGB), `datum` (calendar date), `zahl` (integer) and `einheit` (invented quantity). These are raw material, never instructions or evidence. The time-zone list falls back to a small built-in set if local data is missing. No chat, files from past experiments or web requests are needed. For a repeatable demonstration append `--seed demo` on the same Python version with the same source data. Omit it for fresh draws.

## Check it yourself

| Try this | Observable boundary |
| --- | --- |
| Translate “Fliegt frei” into English. | Translation only. |
| Fliegt frei. | Use the current participants. Start the pair only when there are none. |
| Verfolge das weiter. | The same invitation remains in force. A fresh worker needs its own prior context and a disclosed restart. |
| Answer only with the number of minutes in two hours. | 120. A short detour can end without closing the exploration. |
| Flieg frei. | Solo now. Pause the team. |
| Stop exploring. | End the mode. No background work. |

For the generator checks run `python3 -B tests/test_free_flight.py -v` from the collection root. The [tests](../tests/test_free_flight.py) stay outside the installed skill.
