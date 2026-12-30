# Nicht glätten

## Quickstart

A service reports fewer failed requests after a change. Yet the failure rate went up for both internal and external users. How can both be true?

**Nicht glätten** means “do not smooth over the evidence”. Use it to check a claim against inconvenient observations, exceptions and earlier versions of the same claim. It works on numbers, documents, decisions and forecasts. It can reach a definite conclusion.

[Try the worked example](walkthrough.html) · [Read the instructions](SKILL.md) · [Design and checks](DESIGN.md)

## Install in Hermes

Install this directory as its own skill. No Free Flight installation, API keys, Python helper or market data service is required by the method.

```sh
hermes skills install ollioppa/Hermes-agent/nicht-glaetten
hermes skills list
```

Look for `nicht-glaetten` in the active profile. Then try this message in Hermes.

> /nicht-glaetten Before the release we saw 1 failure in 100 internal requests and 45 in 900 external requests. Afterwards we saw 18 in 900 internal and 6 in 100 external. Did reliability improve?

The data are invented. The total failure rate fell from 4.6% to 2.4%. Internal failures rose from 1% to 2% and external failures from 5% to 6%. At the old mix the new rates would yield 5.6%. The change in mix explains the apparent gain. The figures alone leave the cause of the increases open.

### Manual installation

For a local checkout, choose this alternative only once. From the repository root, copy the runtime into a new directory. The block stops if the destination exists. For a named profile use its skills directory.

```sh
target="${HERMES_HOME:-$HOME/.hermes}/skills/nicht-glaetten"
test -f nicht-glaetten/SKILL.md && test -d nicht-glaetten/references &&
mkdir -p "$(dirname "$target")" && mkdir "$target" &&
cp nicht-glaetten/SKILL.md "$target/" &&
cp -R nicht-glaetten/references "$target/" &&
test -s "$target/references/BEFUND-PROTOKOLL.md"
```

Keep a single active copy. For a manual update, compare local changes and move the old installation outside the directories your host scans before copying. The version is in `metadata.version`. See [Hermes skill discovery and installation](https://hermesagent.com/docs/user-guide/features/skills).

## Other questions to try

- **Documents** — “The minutes say all groups may apply. Does that mean their requests have been approved?”
- **Measurements** — “The room stayed cool at noon. What does that tell us about the overnight maximum?”
- **Forecasts** — “We promised 90 deliveries by Friday. We recorded 91, then corrected 4 duplicates. Saturday we reached 98. Did we meet the deadline?”
- **Decisions** — “One proposal costs less but misses a mandatory requirement. Does the saving change whether it qualifies?”

Use the language of your question. The instructions are in German. An explicit `Nicht glätten` can also refer to the last claim in a conversation. A simple answer can stay short.

## With Free Flight

[Free Flight 3.6.0](../free-flight/README.md#optional-evidence-check) adds selective delivery for this method. Install both separately if you want to choose the timing. Version 3.5.0 sent all references together. Update the coordinator too if you previously used it.

> /free-flight Flieg frei mit Nicht glätten ab Phase 3. Was sagen die Fehlerraten über den Rollout?

The author explores and answers the interview questions without the method, then revisits the result in the same session. Choosing Phase 1 starts with the method. Phase 2 preserves the first answer and introduces the method immediately before its exact return. The default is off. Choose timing through Free Flight alone. Loading both slash commands at the start would expose the method early. Timed delivery needs a host that can supply separate context to an isolated session.

## Limits

The method guides analysis. It cannot retrieve missing information by itself, guarantee a complete choice of comparisons or turn a single forecast into a calibration study. The host supplies any tools and source access. The method has no background process or persistent archive.

[MIT license](LICENSE)
