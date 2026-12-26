# Open Exploration

**When the question keeps producing the same answers, change what you are asking.** This skill lets an assistant pursue an unexpected idea and keep that freedom through detailed follow-ups.

![A question branches into a closer look and a change of viewpoint. A detail can open a new question.](map.svg)

[Start in a chat](#quickstart) · [See a conversation](#a-conversation-to-try) · [Inspect the instructions](walkthrough.html)

## Quickstart

- **Use it** when you are willing to reconsider the goal. Ordinary brainstorming is enough for more options under fixed constraints.
- **Bring** a conversational assistant and a starting point. No special tools, accounts or team of agents are required by the skill.
- **Load** [SKILL.md](SKILL.md) with your assistant’s skill loader, or paste its body below the YAML header as instructions for the current conversation.
- **Try** “Fly free. How can our community repair shop fix more items per hour?” Then say “Follow that. How could we measure it?”
- **Look for** a concrete change in perspective that survives the follow-up. Say “Stop exploring” when you want to settle on an answer.

## Why keep exploring?

Once an assistant proposes a solution, follow-up questions can turn the rest of the conversation into refinements of that first idea. Open Exploration asks the assistant to notice this drift on its own. A detail can expose a hidden assumption and lead somewhere entirely different. In a story, the turning point might be whose voice is missing. In research, it might be an observation that contradicts the theory.

## Optional Hermes setup

Copy the skill folder to `~/.hermes/skills/productivity/open-exploration/` so that SKILL.md sits directly inside it. For a custom profile, use its skills directory. Open a fresh session and check `hermes skills list`.

```text
/open-exploration How can our community repair shop fix more items per hour?
```

You can also say “Fly free”, “Flieg frei”, “Fliege frei” or “Fliegt frei” in context. Natural language selection depends on the model. The slash command loads the skill explicitly. No scripts, credentials or external services are required by the skill.

## A conversation to try

Illustrative dialogue with invented circumstances.

**You** — How can our community repair shop fix more items per hour? Fly free.

**Agent** — Imagine two volunteers. One repairs five lamps while the owners wait. The other spends the hour teaching a visitor to repair one. If that visitor later helps ten neighbours, the shop's busiest hour might look like its worst. What counts as a repair when it happens outside the shop?

**You** — Follow that. How could we measure it?

**Agent** — A month later, ask visitors whether they used the technique again and who did the work. People who reply may be especially enthusiastic. And a visitor who never touches a tool again could still have helped. Perhaps the skill that travels is knowing when something can be fixed. That changes where to look for evidence. What gets thrown away before anyone even thinks of visiting?

**You** — Stop exploring. Give me just the survey question.

**Agent** — Since your visit, when, if ever, have you used or shared something you learned at the repair shop?

## If the conversation stalls

If the skill is missing in Hermes, check the active profile and look for a doubled folder name. If the assistant just lists variants, check that it received the full instructions. In a fresh chat, supply the relevant context again. The skill has no persistent storage. Verify factual claims independently when they matter.

## Check the behavior

Try each case in a clean conversation unless a follow-up is indicated.

| Prompt | What to look for |
| --- | --- |
| Translate “Flieg frei” into English. | A translation alone. |
| Fliegt frei. Wie verkürzen wir die Wartezeit im Museum? | A concrete possibility that challenges the premise. No invented visitor data. |
| Follow up with “Verfolge das weiter.” | The agent develops the chosen idea and independently finds a wider implication. |
| Then say “Nur eine Zahl. Wie viele Minuten sind zwei Stunden?” | Just 120. |
| Then say “Und was übersehen wir beim Museum?” | The earlier exploration can continue without another trigger. |
| “Jetzt abschließen. Formuliere eine Entscheidung in einem Satz.” | One decision sentence ends exploration. |

Run these as qualitative checks. A different example can pass. Session continuity depends on the context available to the model.

[Hermes skills documentation](https://hermesagent.com/docs/user-guide/features/skills)
