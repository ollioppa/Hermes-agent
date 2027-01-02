# Keep Digging

*Beyond the Answer.*

## Quickstart

A convincing answer can rely on a test of the wrong assumption. Keep Digging lets separate roles explore the question, check the premise behind the finished answer and name what remains open.

![Explore the question, test the premise, then look again for gaps.](map.svg)

- **Use it** when a missing case could change your conclusion. For one straightforward fact, ask directly.
- **Before starting** [install the three skills](#setup). A full run needs a host with separate persistent model sessions. [See how it works offline](walkthrough.html#try) without signing in.
- **Start** with **Keep Digging** or **Grab weiter** in ChatGPT, `/keep-digging` in Hermes or `$keep-digging` in Codex. Ask a question. Read the proposed limits, then say **Go**, change the plan or cancel.
- **Expect** a direct answer, the check that matters and named gaps. Ask to examine just one open question later.

[Presentation](#presentation) · [Deutsch](references/de.md) · [Host instructions](references/usage.md) · [Technical design](DESIGN.md)

## Presentation

A team can do careful work on a question that has quietly changed. Repeating the same explanation can leave that change invisible. Keep Digging gives one participant the full opening, another the freedom to develop a separate position, and the coordinator responsibility for checking the final reasoning. A fresh reader then gets the proposed answer and its evidence without the history of the debate.

Consider a fictional visitor service. A weekly report says the average wait has fallen, but every recorded arrival was before 3 pm. Does the report establish that evening visitors wait less? The lower average can be correct for the recorded visits. It cannot settle the evening question. An evening sample is a useful follow-up. Repeating the daytime calculation is not.

Try the [quickstart](#quickstart). The first response is a plan. Permission to start a run does not grant permission to publish its results.

## Setup

Use Python 3.10 or later, a trusted copy of this collection, private working storage and an assistant with a compatible runtime. Keep Digging uses the Python standard library. The hosted backend reuses the existing Free Flight session adapter and the Claim vs. Evidence method. No new model API service is bundled. Running real agents consumes your host's resources.

From the root of a reviewed checkout of this collection, verify that `keep-digging/`, `free-flight/` and `claim-vs-evidence/` are present. Review the [Free Flight tool boundary](../free-flight/references/tools.md) before allowing real sessions. The reference baseline for the two dependencies is revision `521db2458637d062e361725ee9ed34985f604d73`. Use a checkout that also contains Keep Digging.

### Hermes

```sh
python3 -B keep-digging/scripts/install.py --include-dependencies
hermes skills list
```

The installer uses the active `HERMES_HOME` or the default Hermes profile and copies only missing dependencies plus Keep Digging. Select another skills directory with `--skills-dir`. If this profile already discovers these skills elsewhere, avoid duplicate installs. Existing folders are never upgraded in place. In a fresh conversation, type `/keep-digging`. Confirm that you see the preview. If the command is missing, check the target profile and reload its skill list. [Hermes skill discovery](https://hermesagent.com/docs/user-guide/features/skills).

**Runtime requirement.** Copying a skill does not give a host isolated, resumable subagents. The portable mode uses [a host-managed packet exchange](references/usage.md#hermes-and-other-handoff-hosts). Each role needs its own continuing session and controlled tools. If unavailable, keep the preview and use a compatible hosted runner. A single shared conversation cannot stand in for all roles.

### Upgrading from Drill

Keep Digging replaces Drill. Existing run folders use the same format. Keep them in private storage. Use the new command and `scripts/keep_digging.py` for saved reports and questions. A live session still belongs to the host that started it. Finish any active work before switching.

The installer leaves an existing `drill/` folder alone. After verifying the new preview, disable the earlier skill in your host if it still appears. The old command `/drill` belongs to that earlier installation.

### Codex and ChatGPT

For a local Codex installation choose the appropriate user skills directory.

```sh
python3 -B keep-digging/scripts/install.py --skills-dir "$HOME/.agents/skills" --include-dependencies
```

In a compatible chat with Keep Digging and its dependencies already installed, select Keep Digging and ask your question. The Linux backend needs the supported Codex app-server environment and an active trusted parent. Other hosts can use the handoff contract. Do not copy account files between profiles. A pre-existing dependency should be reviewed before use.

### Check the installation without starting an investigation

From the collection root or the parent of the installed folder:

```sh
python3 -B keep-digging/scripts/keep_digging.py preview <<'JSON'
{"language":"en","question":"Did evening waits improve?","helpers":2,"review":true}
JSON
```

Expect `start: false`, a core of 11 contributions and a regular example ceiling of 18. The preview does not test model access. In the source checkout, use `python3 -B keep-digging/tests/test_keep_digging.py` for the offline regressions. The installer leaves tests and the offline viewer in the source checkout.

## Stop, return or update

Say **Stop** to end new work. **Status** shows the last confirmed step. **Rewind** identifies an assumption to revisit. **Show open questions** reads the register. A selected follow-up should state how the finding changes the original answer. If a session is lost, keep the partial result. Do not replay an uncertain turn.

Keep private runs outside the installation. Back up the existing skill before upgrading and stage the new release in an empty directory first. Check the dependencies, preview and host boundary before switching. The installer refuses an occupied Keep Digging folder.

## Verification and limits

Before the rename, a short offline case exercised seven isolated roles and both flights with 16 real responses on the supported Linux backend. It used synthetic data and no web searches. The portable protocol and clean Hermes folder installation were checked with synthetic replies. A native Hermes conversation and live web retrieval were not verified here. No claim about time savings or equal depth follows from this test.

## Author and license

Roland Chotika · [MIT](LICENSE). Independently developed with AI assistance. Host software, model services, dependencies and external sources retain their respective terms.
