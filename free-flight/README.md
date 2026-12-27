# Free Flight

## Quickstart

- **When to use it.** A follow-up can turn the first idea into a plan you never chose. Free Flight keeps questioning the goal as you go deeper. For a settled task, ordinary chat is enough.
- **What changes.** In team mode, agents get the same question without assigned roles. You can discover an angle the coordinator never thought to ask about. They may also agree.
- **What you need.** One assistant with [these instructions](SKILL.md). For a real team the host must support delegation. [Install for your host](#setup) or paste the entire file into a fresh chat as instructions.
- **Try it.** Send “Fliegt frei. How can our library seat more readers?” Use “Flieg frei” to explore solo.
- **Check the result.** Check which assumption was examined, even if it held up. Verify participation in host activity where available. Names alone prove little. If delegation is unavailable, expect an explicit solo answer. Then say “Verfolge das weiter” (go deeper). The assistant can still reconsider the goal without another invitation.

![Solo can reopen the goal. Team adds two independent paths from the same question.](map.svg)

[See the offline walkthrough](walkthrough.html) · [Run the checks](#check-it-yourself) · [Design and evidence](DESIGN.md)

## Setup

### ChatGPT

In a workspace with Skills, open Skills → Add → Create with editor. Use
`free-flight` as the name and the description from [SKILL.md](SKILL.md).
Paste the body below the closing frontmatter delimiter as instructions.
Save, start a new conversation and select Free Flight. If already installed,
just select it. Without Skills, use the paste path above for this chat.

### Codex and Hermes

From a parent directory, get the public source once. If you have it already,
use your current checkout and enter its root.

```sh
git clone https://github.com/ollioppa/Hermes-agent.git
cd Hermes-agent
```

Choose one block. These first-install commands stop if the target folder
exists. For an update, compare your local copy before replacing it.
If copying fails, return to the repository root and check that
`free-flight/SKILL.md` exists. If the new target folder is still empty,
rerun only the copy command without its trailing &&, then check discovery.

**Codex** (personal installation)

```sh
mkdir -p "$HOME/.agents/skills" &&
mkdir "$HOME/.agents/skills/free-flight" &&
cp free-flight/SKILL.md "$HOME/.agents/skills/free-flight/"
```

In a new session select `$free-flight` and add the prompt from the Quickstart.
For a project install use the project's `.agents/skills` directory instead.

**Hermes** (default profile)

```sh
mkdir -p "$HOME/.hermes/skills" &&
mkdir "$HOME/.hermes/skills/free-flight" &&
cp free-flight/SKILL.md "$HOME/.hermes/skills/free-flight/" &&
hermes skills list
```

For another profile use its skills folder. Look for `free-flight`, open a
new session and send the following message.

```text
/free-flight Fliegt frei. How can our library seat more readers?
```

### If the wrong skill answers

Older Open Exploration installs recognize the same phrases. Keep just
Free Flight enabled for natural-language selection or select it explicitly
as above. Model selection varies. Confirm actual agent calls in the host
activity log if available. Two names in an answer alone cannot prove dispatch.
If the host lacks delegation, installing the file cannot add it.

## Check it yourself

| Message or situation | Observable behavior |
| --- | --- |
| Translate “Fliegt frei” into English. | Translation only. |
| Flieg frei. How can our library seat more readers? | One assistant can question why existing chairs go unused. |
| Fliegt frei! | With delegation and no current participants, DAEDALUS and ICARUS receive the same question and full brief separately. |
| Verfolge das weiter. | Follow the chosen idea while keeping room to change direction. |
| Fliegt frei! | Continue the same team. A task with just one existing agent keeps that one. |
| Answer only with the number of minutes in two hours. | 120. Exploration can resume afterwards. |
| Stop exploring. | End the mode. |

The initial question may change from “Where can chairs fit?” to “Why does a
free chair feel taken?” A lamp could mark a place as available. Another
path asks whether the library could borrow empty rooms nearby. These are
hypotheses. The skill promises neither a particular discovery nor a verdict.
A fresh chat needs the question again. No background job runs.
