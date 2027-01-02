# AI-assisted work you can inspect, verify, and resume

Nine practical projects by **Roland Chotika**, developed with AI assistance. Turn an unclear question into a useful handoff, challenge a consequential decision, or deliver a change with evidence you can return to later.

![Free Flight starts from an aim, alone or with independent agents. Claim vs. Evidence checks conflicting evidence. Two areas: clarify, challenge and deliver work; collect market data and research opportunities. Documentation Guide helps explain either.](docs/project-map.svg)

**[Open the visual project guide](https://ollioppa.github.io/Hermes-agent/)** — examples and interactive walkthroughs, directly in your browser.

**Prefer to stay on GitHub? [See a worked before-and-after example](documentation-guide/example.md).** No installation or account needed. It shows the collection's underlying approach: make the inputs, result and checks inspectable—not just the assistant's final answer.

## Pick the problem you have

### “Does the answer still address my question?”

- **[Keep Digging](keep-digging/README.md#quickstart)** · *Beyond the Answer.* Explore the question, check the strongest premise in the proposed answer and identify what remains open. Follow one gap later. [Try the example](https://ollioppa.github.io/Hermes-agent/keep-digging/walkthrough.html#example) or [install with Free Flight and Claim vs. Evidence](keep-digging/README.md#setup).

### “Why does the AI keep refining the same idea?”

- **[Free Flight](free-flight/README.md#quickstart)** lets one or two AI agents explore a question independently. Open **Free Flight** to see how it works. Research waits for your next message. Reply **Go** or describe what you want in your own words. [Revisit any idea](free-flight/README.md#choose-what-to-follow), including one that first appears during an interview. [Read the introduction](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html).

### “The overall numbers improved. Did anyone get a worse result?”

- **[Claim vs. Evidence](claim-vs-evidence/README.md#quickstart)** keeps the exception a summary might leave out and tests whether it changes the conclusion. Use it alone in Hermes or choose when it joins a Free Flight. [Try a worked example](https://ollioppa.github.io/Hermes-agent/claim-vs-evidence/walkthrough.html).

### “I need to decide what to build—and finish it properly.”

- **[Project Discovery](project-discovery/GUIDE.md#quickstart):** turn an unclear request into a saved answer or implementation handoff. Unlike an ordinary chat, the result explicitly carries evidence, unresolved questions and the next person's starting point.
- **[Decision Council](decision-council/GUIDE.md#quickstart):** challenge an important plan through independent perspectives, then read a verdict with supporting findings. For a simple question, a normal chat is enough.
- **[Delivery Workflow](delivery-workflow/GUIDE.md#quickstart):** carry an authorized change through implementation, actual checks and a saved handover. Return to its recorded state instead of reconstructing progress from chat history.

These can be used separately or as **Discovery → Council → Delivery**. You control the handoffs; this is not an automatically connected pipeline.

### “I need market inputs or a research process I can inspect.”

- **[Market Data Collector](market-data-collector/GUIDE.md#quickstart):** collect market series, calculate indicators and read structured snapshots. Its offline example produces a synthetic JSON snapshot using the real calculation code.
- **[Opportunity Radar](opportunity-radar/GUIDE.md#quickstart):** move from an investment idea to a sourced research proposal and an explicitly accepted watchlist or position. Its offline example produces a reader report and demonstrates state changes without sending mail or placing orders.

These are separate projects, not a bundled data feed or trading system.

### “I need someone else to understand the result.”

**[Documentation Guide](documentation-guide/README.md#quickstart)** turns source material into instructions with prerequisites, actions, expected results and recovery. Start with the [worked example](documentation-guide/example.md), then apply the method to your own document.

## Try one thing

**No setup:** open the [Documentation Guide example](documentation-guide/example.md). Compare **Before**, **After** and the preservation check.

**Prefer code?** Follow the [Market Data Collector guide](market-data-collector/GUIDE.md#quickstart) to install its dependencies and run its credential-free offline example. The output is explicitly synthetic, not current market information.

```sh
git clone https://github.com/ollioppa/Hermes-agent.git
cd Hermes-agent
```

Choose one project; there is no shared installer or Python environment. Agent workflows need the host capabilities listed in their guides. Keep private reports and credentials outside the public checkout, and read the project's safety instructions before live reads or writes.

## Explore the implementation when you need it

Each project includes a self-contained walkthrough. Open it directly below—no download or account required. You can also download the HTML from the repository for offline use. No project code runs when you open it.

- [Claim vs. Evidence walkthrough](https://ollioppa.github.io/Hermes-agent/claim-vs-evidence/walkthrough.html) · [Quickstart](https://ollioppa.github.io/Hermes-agent/claim-vs-evidence/walkthrough.html#try) · [Explore sources](https://ollioppa.github.io/Hermes-agent/claim-vs-evidence/walkthrough.html#sources) · [Manifest](claim-vs-evidence/walkthrough.json)
- [Keep Digging walkthrough](https://ollioppa.github.io/Hermes-agent/keep-digging/walkthrough.html) · [Quickstart](https://ollioppa.github.io/Hermes-agent/keep-digging/walkthrough.html#try) · [Explore sources](https://ollioppa.github.io/Hermes-agent/keep-digging/walkthrough.html#sources) · [Manifest](keep-digging/walkthrough.json)
- [Free Flight walkthrough](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html) · [Quickstart](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#try) · [Explore sources](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#sources) · [Manifest](free-flight/walkthrough.json)
- [Discovery walkthrough](https://ollioppa.github.io/Hermes-agent/project-discovery/walkthrough.html)
- [Council walkthrough](https://ollioppa.github.io/Hermes-agent/decision-council/walkthrough.html)
- [Delivery walkthrough](https://ollioppa.github.io/Hermes-agent/delivery-workflow/walkthrough.html)
- [Collector walkthrough](https://ollioppa.github.io/Hermes-agent/market-data-collector/walkthrough.html)
- [Radar walkthrough](https://ollioppa.github.io/Hermes-agent/opportunity-radar/walkthrough.html)
- [Documentation method walkthrough](https://ollioppa.github.io/Hermes-agent/documentation-guide/walkthrough.html)

All nine walkthroughs refer to a fixed source revision. They show how each project works without running it. Keep Digging, Free Flight and Claim vs. Evidence have English navigation and searchable offline sources. The other six use German navigation. The comparison in Claim vs. Evidence uses invented numbers. Each HTML file has a JSON manifest alongside it.

<details>
<summary><strong>Verification, provenance and limits</strong></summary>

### What was verified

- **Market Data Collector:** clean Python 3.14.5 installation on macOS; 255 tests passed; the offline consumer ran twice with identical output; import and network/write isolation checked.
- **Opportunity Radar:** clean Python 3.13 installation; 132 tests passed at export preparation, including a run at the final export location; offline smoke/demo exercised persistence and reader paths. Canonical prompts and selected research references are included.
- **Documentation Guide:** method preservation reviewed; example commands executed; local links and packaged entry files checked.
- **Workflow projects:** local nominal checks saved a Discovery report, completed the Council coordinator using explicitly synthetic role responses, and completed a small text change with Delivery verification. These do not establish live model execution or universal host compatibility.
- **Claim vs. Evidence** checks individual observations against a claim and its comparison group. [Review the boundaries](claim-vs-evidence/DESIGN.md).
- **Keep Digging** checks how an answer changes under review. [See the role order, shared evidence and follow-up rules](keep-digging/DESIGN.md).
- **Free Flight** combines independent exploration, optional context samples and local chance events with a separate review. [See the checks and host limits](free-flight/DESIGN.md).
- **Earlier walkthroughs:** all six passed recorded desktop and mobile browser checks. This establishes tested navigation and layout behavior, not independent reader comprehension.

These are scoped checks, not guarantees of investment performance, live-provider availability or mail delivery. Synthetic examples are not market observations. Historical macro inputs omitted from Market Data Collector must be supplied lawfully for its optional full macro workflow. Project-specific limitations remain in the component documentation.

### About this collection

The repository name is **Hermes-agent**. This is an independent project collection, not the Hermes Agent framework or an official Nous Research distribution.

These are sanitized exports with new Git history. Private operational repositories, their histories, personal databases, credentials, account configuration and internal review logs are excluded. Preparation-stage statements in historical source excerpts describe the original snapshot, not the current publication status.

### License

Each project includes an **MIT LICENSE**. Third-party notices, dependency licenses and market-data rights remain separate; see each component's provenance/rights documents. Code licensing does not grant redistribution rights to provider data.

</details>
