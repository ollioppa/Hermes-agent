# Open Exploration

## Why does the AI keep refining the same idea?

You ask for fresh ideas. The assistant suggests a solution. You ask how it would work. A few turns later, you’re fine-tuning a plan you never chose. Every answer made sense, but you had to notice that the alternatives had disappeared.

**Open Exploration** asks the assistant to spot that shift itself. It answers your follow-up, then uses what it learned to question an assumption, explore another direction or reconsider the goal. You can say “go deeper” without having to keep saying “step back.”

![One path refines the first idea. The other follows a detail back to the goal.](map.svg)

[Compare two answers](GUIDE.md#one-question-two-answers) · [Try it in a chat](GUIDE.md#quickstart) · [Offline walkthrough](walkthrough.html) · [Source manifest](walkthrough.json)

## When does that help?

A repair shop asks how to fix more items per hour. A faster queue might help. But what if one slow repair teaches a visitor to fix the next three at home? A team that counts only work done in the shop might cut the very activity that helps people most.

If clearing today’s queue really is the goal, a direct scheduling question is enough. Use this skill when you’re still open to changing what counts as success.

## Try it in a conversation

If a follow-up makes the assistant polish its first idea, this skill asks it to reconsider the assumptions on its own. [Quickstart](GUIDE.md#quickstart)

Load [SKILL.md](SKILL.md) in a compatible assistant or paste from the “Open Exploration” heading to the end of the file into a chat. Ask “Fly free. How can our community repair shop fix more items per hour?” Then ask “How would we measure that?” Look for an answer that also questions an assumption on its own. More ways to time repairs still assume speed is the goal. Asking what visitors later repair at home changes what counts as success.

The Markdown file carries the behavior. The walkthrough displays the instructions offline. It runs no agent. Outcomes depend on the model and retained context. This package contains no integrations, persistent memory or independent permission to act.

## Origin and rights

Created by Roland Chotika with AI assistance. This standalone edition contains original instructions, documentation and illustrative examples. The [MIT License](LICENSE) covers this package. Third-party products and services retain their own terms. No affiliation or endorsement is implied.
