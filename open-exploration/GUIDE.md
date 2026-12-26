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

- **When to use it** — You ask how one suggestion would work. After a few follow-ups, the assistant is polishing a plan you never chose. You keep having to interrupt to get alternatives back on the table.
- **What changes** — Open Exploration asks the assistant to notice that drift itself. It answers the detail you asked about, then follows a clue that could change an assumption or even the goal. The invitation stays active through follow-ups in this conversation. If you already know the goal and only want a list of options, ask directly.
- **Load it** — In a compatible assistant, load [SKILL.md](SKILL.md). In an ordinary chat, paste the instructions from the heading “Open Exploration” through the end of the file. [Hermes setup](#optional-hermes-setup) is optional.
- **Try two turns** — Ask “Fly free. How can our community repair shop fix more items per hour?” Pick an idea from the reply. Ask “How would we measure that?” and name the idea. You can also start with “Flieg frei”.
- **Check the second reply** — Does it answer the measurement question and spot something the proposed measure misses, without another invitation? If the first reply assumes speed matters, the next might ask whether counting repairs penalizes teaching. If it already suggested teaching, the follow-up might ask what visitors later fixed at home. Another stopwatch would leave the original assumption untouched.
- **Finish** — Say “Stop exploring. Give me one measure.” Expect one measure. In a fresh chat, supply the context again.

![A measurement question can refine the queue or reveal what visitors learned.](map.svg)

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
