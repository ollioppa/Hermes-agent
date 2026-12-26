# Open Exploration

## Why does the AI keep refining the same idea?

You ask for fresh ideas. The assistant suggests a solution. You ask how it would work. A few turns later, you’re fine-tuning a plan you never chose. Every answer made sense, but you had to notice that the alternatives had disappeared.

**Open Exploration** asks the assistant to spot that shift itself. It answers your follow-up, then uses what it learned to question an assumption, explore another direction or reconsider the goal. You can say “go deeper” without having to keep saying “step back.”

![One path refines the first idea. The other follows a detail back to the goal.](map.svg)

[Compare the answers](#one-question-two-answers) · [Quickstart](#quickstart) · [Optional Hermes setup](#optional-hermes-setup) · [Offline walkthrough](walkthrough.html)

## One question, two answers

**“How can our community repair shop fix more items per hour?”**

These invented replies show two useful ways to answer. A regular assistant can produce either. The skill makes reconsidering the goal an ongoing instruction.

**If the queue is the problem** — “Sort jobs by estimated repair time. Give quick fixes a separate bench so a long job won’t hold up everyone else.”

**If the goal is still open** — “One volunteer fixes five lamps. Another spends the hour teaching a visitor to repair one. If that visitor later fixes three more at home, which repairs will the shop ever hear about?”

The first answer helps people waiting today. The second exposes a choice. A team that rewards speed might discourage teaching, even if it wants people to become more self-sufficient.

## What happens when you ask for detail?

**You** — Follow that. How could we measure it?

**Assistant** — A month later, ask visitors whether they used the technique again. People who reply may be especially enthusiastic, so keep their answers separate from the shop’s repair count.

There’s another possibility. A visitor might never pick up a tool again but start recognizing which broken items are worth saving. A survey about repairs alone would miss that change. What did people keep that they would previously have thrown away?

That last question is the behavior to look for. The assistant answered the request for a measurement, then noticed a blind spot in its own suggestion. You didn’t have to ask for another round of ideas.

**You** — Stop exploring. Give me just one survey question.

**Assistant** — Since your visit, what, if anything, have you kept that you would otherwise have thrown away?

## Quickstart

- **Use it** when you are willing to reconsider the goal. Ordinary brainstorming is enough for more options under fixed constraints.
- **Bring** a conversational assistant and a starting point. No special tools, accounts or team of agents are required by the skill.
- **Load** [SKILL.md](SKILL.md) with your assistant’s skill loader, or paste its body below the YAML header as instructions for the current conversation.
- **Try** “Fly free. How can our community repair shop fix more items per hour?” Then say “Follow that. How could we measure it?”
- **Look for** a concrete change in perspective that survives the follow-up. Say “Stop exploring” when you want to settle on an answer.

## Optional Hermes setup

Copy the skill folder to `~/.hermes/skills/productivity/open-exploration/` so that SKILL.md sits directly inside it. For a custom profile, use its skills directory. Open a fresh session and check `hermes skills list`.

```text
/open-exploration How can our community repair shop fix more items per hour?
```

You can also say “Fly free”, “Flieg frei”, “Fliege frei” or “Fliegt frei” in context. Natural language selection depends on the model. The slash command loads the skill explicitly. No scripts, credentials or external services are required by the skill.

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
