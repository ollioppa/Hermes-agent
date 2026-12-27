# Free Flight 2.0.0

## Reader and decision

For a newcomer whose first proposal has become the default, and for returning
users of Open Exploration. A normal follow-up can keep refining that proposal,
leaving it to the user to reopen the question. The standing invitation in
[SKILL.md](SKILL.md) keeps both the starting point and the goal optional, even
after a deep dive. A participant may stay. A team shares context without a
coordinator assigning the alternatives. This permits an unanticipated angle
without promising a breakthrough or imposing a topic switch. A settled task
usually needs only an ordinary request.

Preserve that distinction before examples in both the English GitHub
[Quickstart](README.md#quickstart) and [offline guide](walkthrough.html).
Each path needs the benefit, a small graphic, a first action and a way to
recognize participation. Check at 1366 × 768 and phone width. The German
invitations remain usable. Explain updates and capability limits in setup.

## Decisions and sources

The maintainer's PARALLAX experiments informed the invitation and chance
interface. They are exploratory observations, not comparative evidence of
creativity. PARALLAX is the research history. Open Exploration and Free
Flight now share one entry. The former forced change of perspective and the
obligation to demonstrate an outcome were retired together. The original aim
remains available to the coordinator. It is never a condition for ending a turn.

The skill file owns conversational behavior. The optional [chance tool](scripts/chance.py)
owns the draws. The host chooses real delivery opportunities. One opportunity
can pass silently. Repeated calls to manufacture a hit would defeat that design.
No model can be inferred to have used a line from textual resemblance alone.
No automatic reading of chat archives or private data. The optional sources
are intentionally finite and can bias what appears.

- [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Codex discovery](https://developers.openai.com/codex/skills/)
- [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills)
- [Hermes delegation](https://hermesagent.com/docs/user-guide/features/delegation)

## What was checked

- A reader saw each opening without examples. Both conveyed how the first
  proposal can become a default and how continued permission to revisit
  the question changes the next turn. The Quickstart now says “with or
  without a topic”. The guide clarifies that a new team starts with two
  and an existing team keeps its members. The chair example illustrates
  why assigning layouts up front would preselect the answer.
- The standalone HTML, migration link and a local rendering of the Markdown
  were checked at 1366 × 768 and 375 × 812. The embedded instructions match
  the runtime file. Check the README and HTML together after changes.
- In one private field exercise, two independently started agents first
  worked through a detailed case. Both then received the same context and
  invitation. Both followed a later date into similar imaginary settings.
  No outcomes or roles were assigned. This shows that overlap can occur.
  No personal inputs or transcripts are shipped.
- The [generator tests](../tests/test_free_flight.py) cover seven sources,
  seeded draws, silent and visible encounters, delay bounds, and invalid
  options. A reader also checked trigger, continuity, missing delegation and
  stop cases against the text. That checks interpretation only.
- Both documented local copy paths and their refusal to overwrite existing
  installs were exercised. Native Hermes and standalone Codex selection,
  automatic routing, long-session retention and mid-turn message delivery
  remain dependent on the host. A tool call cannot add those capabilities.
