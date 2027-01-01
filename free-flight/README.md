# Free Flight

## Quickstart

- **Why** · An early solution can narrow the question. One or two agents can explore independently and challenge your assumptions.
- **Open** · Say **Free Flight**. You’ll see the plan. Research waits for your reply.
- **Reply** · Say **Go** to start, even without a topic. A topic or your own instructions also start the flight. You can inspect settings first or cancel.
- **Expect** · Read the first answer and up to five more per agent. A new idea can emerge when the host interviews the agents or even later.
- **You need** · Free Flight installed. The default single agent needs the Codex command-line tool. A pair can also use separate conversations provided by the app.

**[Set up Free Flight](#setup)** · [Read the introduction](#presentation) · [Open the visual guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html)

![Team example. One aim branches into two separate conversations. Each author revisits their own reply. You choose what to follow.](map.svg)

**Only the name matters.** In ChatGPT say **Free Flight**. In Codex select `$free-flight`. In Hermes send `/free-flight`. These are three ways to open the same preview. You can include a question straight away. Even then, the host waits for your next message before gathering information, running experiments or starting an agent.

**Your next message can be the whole instruction.** For example, “How could our library feel more welcoming? Give me two independent views, one answer each, with no web searches.” You can also start without a topic. Agents may use public sources and a temporary Python lab where available. Tell the host about any limits before starting.

**How to tell it worked.** Look for distinct sessions and the original contributions, including any ideas the authors later dropped. An agent may stop without proposing a solution. Two names in one answer do not establish isolation. The host reports a missing optional tool. It pauses if isolation or a required capability is missing.

**Choose what happens next.** The host normally interviews each team member separately. For solo, ask for an interview. You can [pick up a new idea afterwards](#choose-what-to-follow) even after all automatic returns are used. Say **Continue with that** to continue with its author or **Stopp** to finish.

[Host instructions](SKILL.md) · [Choose settings](#choose-your-settings) · [Updating from Open Exploration](#updating) · [Design and checks](DESIGN.md)

## Presentation

Ask for improvements to a proposal and every answer can inherit its biggest assumption. That works when you already know what to build. It can hide a better question when you are still deciding.

Leave the proposal out. One or two AI agents explore your aim and limits in separate conversations. By default they never see each other’s replies. You can revisit any shared idea. The most useful question may come up when the host interviews the agents. It might even occur to you later as you compare their replies.

![Team example. One aim branches into two separate conversations. Each author revisits their own reply. You choose what to follow.](map.svg)

[How to start a flight](#quickstart) · [Explore the sources](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#sources)

### What changes in practice?

An agent can now follow a hunch by looking up a public source, writing a small calculation, doing both or leaving it alone. The invitation stays the same. A conversation may change direction after a surprising result or during the interview. A suggested experiment is different from a completed one. The host can report what actually ran and what remains uncertain.

Ask for a better seating plan and the conversation may stay on chairs. Give the aim of a welcoming library and an explorer might ask who leaves before reaching the desk. In the interview the same explorer might notice an assumption behind that question. The [library example](#a-first-conversation) shows how a follow-up can change what you would look for on your next visit.

The point is to leave room for a different question. A flight can also return to the original idea. [Choose your settings](#choose-your-settings) or [begin with the defaults](#quickstart).

## If a flight cannot start

| What you see | What to check |
| --- | --- |
| The host can only reply in the current chat | For a separate solo session it needs Codex CLI. An explicit request to **explore in this chat** stays in this conversation with its history and no automatic returns. |
| A team member disappears | Pause that route and report the lost context. A fresh response cannot stand in for the missing session. |
| You explicitly requested Phase 2 with zero returns | Resolve the conflict before launching. The host may not quietly add a return. |
| You cannot tell whether a return happened | Check the actual delivery and remaining count. A host should label what it could not verify. |

## Choose your settings

Ask to see the settings at any point. Before a flight this keeps the start on hold. During a flight you keep the same participants and remaining turns.

- **How far can the idea drift?** You can keep a question fixed, let the agent reframe it or even let it leave the original goal behind.
- **How many extra turns?** The first answer is separate. Say “Just one answer each” for no automatic follow-ups. The agent can always stop early.

[Open the two sliders](https://ollioppa.github.io/Hermes-agent/free-flight/references/controls.html) or use [the offline page](references/controls.html). ChatGPT and Codex can show them on supported displays. Hermes asks in text. Send the prepared reply in the waiting chat or just describe what you want. Copying, moving a slider or closing the page sends nothing. To cancel a pending flight, tell the chat.

The optional codes below are shortcuts. They also wait for your reply when used in the opening message. Some settings require [Claim vs. Evidence](#optional-evidence-check). The host pauses if the selected method is unavailable.

<details>
<summary>What changes behind the sliders?</summary>

| Maximum altitude | What may change | Return | Claim vs. Evidence |
| --- | --- | --- | --- |
| H1 Check | Check only the stated claim | Mirror | Before the opening |
| H2 Go deeper | Keep the question, explore different explanations | Mirror | Before return 1 |
| H3 Explore | Reframe the question within the topic, keep the goal | `What next?` | After the interview |
| H4 Detours | Change topics and come back to the goal | `What next?` | After the interview |
| H5 Free flight | Even the goal may be dropped | Mirror | Off |

A mirror repeats only that explorer’s last complete reply verbatim. The alternative sends only the literal two words and question mark in the same conversation. An explorer can stop early in either mode. The [evidence check](#optional-evidence-check) needs the separate method when active. These presets describe permissions and delivery timing. They cannot predict originality or depth.

**H5 R5** is the default proposal. **R0** keeps only the isolated opening for exploration. At H2 this also skips the automatic check. At H3 and H4 the interview and separate check still follow unless declined. They use no returns. **R10** allows at most eleven exploration turns per author including the opening. R limits automatic returns. You can still [ask a follow-up after the interview](#choose-what-to-follow), even at R0. This does not replenish the allowance.

> Two agents, maximum altitude, but only three rounds.

This is H5 R3. Explicit limits, a custom return count, a particular feedback mode, model, reasoning effort or method timing override the corresponding defaults for this flight. The host checks availability before starting. You can explicitly ask to stay in the current conversation without automatic returns.

</details>

### Optional evidence check

> Who leaves the library before reaching the desk? Check the evidence after the interview.

The optional method keeps individual findings visible when the author draws a conclusion. The altitude preset sets the timing unless you specify it. The same choices apply to solo and team flights.

| Choice | What happens |
| --- | --- |
| Off | The method stays off, even for market questions. |
| Phase 1 | Each explorer receives the method before the first answer. |
| Phase 2 | The first answer is free. The author receives the method separately just before the first return in either mode. |
| Phase 3 | Exploration and the interview stay free. Afterwards each author checks their own contribution in the same conversation. You can decline the interview and keep the check. |

If you say **with Claim vs. Evidence** and omit the phase, the host uses Phase 2. This requires at least one return. Choosing zero never adds a round. A stop cancels pending steps. The original and the check stay separate.

Free Flight includes the [delivery instructions](references/nicht-glaetten.md) and [helper](scripts/nicht_glaetten.py). [Install Claim vs. Evidence separately](../claim-vs-evidence/README.md#install-in-hermes) if you want to use this option. Use the Free Flight command alone for timed delivery. Loading both methods in the opening message would reveal the method early. The coordinator adds the financial and forecast references only where applicable and omits the development cases. The host needs access to a trusted copy of `claim-vs-evidence` and a way to insert context without starting a turn. If either is missing, it pauses and explains why. Ordinary flights work without this dependency.

## A first conversation

> **You** · Free Flight
>
> **Host** · Nothing has started. One agent can explore freely. You can read its first answer and up to five more. It may use public sources and a temporary Python lab. Say “Go” or give me a topic or instructions to start. You can also inspect the settings or cancel.
>
> **You** · I want more people to feel welcome in our library. Let two agents explore this independently.

A new team starts two separate unnamed conversations. If your app shows activity, look for two actual tasks. Two names alone prove nothing. Changing to solo requires your agreement.

In this fictional example the host leaves out an earlier discussion of chair layouts. One agent asks why people put bags on empty seats. The other suggests counting people who leave before reaching the desk. Both agents could have chosen the same question.

After exploration the host interviews each team member separately, first about what they pursued and then about influences and uncertainties. You can decline. Solo interviews are by request and included in Phase 3 unless declined.

## Choose what to follow

**In the interview**, the second agent names an assumption missing from both replies.

> I treated a short visit as a failed visit. In one minute you could give up looking for the desk or return a book and leave happy.

**Afterwards**, you might wonder how to tell those visits apart. Ask that agent in the same conversation.

> If you were in my place tomorrow morning, what would you look for?

**A possible reply** changes the question again.

> I’d stand just inside the entrance. Can I see where to return a book before I join the queue?

The original suggestion was to count quick exits. The agent questioned that measure in the interview. The idea of checking what a visitor can see from the door came later, in response to your question. Keep all three contributions distinct.

You might also notice a connection neither agent mentioned. What do a visitor at the door and a reader looking at a seat with a bag on it have in common? Both may be wondering, “Can I use this?” That question could be yours, even if neither interview contains those words.

| Your next message | What happens |
| --- | --- |
| “I’m interested in the remark about returning books in the interview.” | The host acknowledges your interest. No new round or forwarding. |
| “I’m interested in the link between the entrance and the bag on the chair.” | Your own new thought can stand without a source passage. |
| “What would you do in my position?” | Ask the relevant author in the same session. This works even after the last automatic return. |
| “Go back to the earlier objection.” | Return to the author in the existing context, even if they later dropped it. |
| “Start again independently. Just take the question about short visits.” | Start fresh with that question, leaving the seating discussion behind. |
| “I’d like to discuss how to count visits with both of you.” | Begin a focused dialogue within the sharing scope you chose. |

“What next?” continues with the relevant participants. A narrow question still gets a direct answer. An explicit switch to solo pauses the team. A stop or a move to execution ends exploration.

Quote a passage, point to an image or give a number from the reader. A document carries the words across chats. A real continuation requires the original session. The host discloses unavailable context.

Messages, fragments, duplicates and later corrections remain accessible in order. A concise overview can link to the originals. In a short conversation the visible thread can be enough. Private notes stay out.

### Optional offline view for the host

The coordinator can include approved interview replies and later contributions alongside the original exploration in a numbered HTML page. No agent needs to change how it responds. From the repository root, try this fictional example in a fresh temporary folder using Python 3.9+.

```sh
folder="$(mktemp -d)" &&
python3 free-flight/scripts/contributions.py --lang en > "$folder/contributions.html" <<'JSON'
[
  {"conversation":1,"kind":"message","text":"Why put a bag on an empty seat?"},
  {"conversation":2,"kind":"answer","text":"Count people who leave before reaching the desk.","context":"A short visit can be successful. See the interview in #3."},
  {"conversation":2,"kind":"review","text":"I treated a short visit as a failed visit. In one minute you could give up looking for the desk or return a book and leave happy."},
  {"conversation":2,"kind":"answer","text":"I’d stand just inside the entrance. Can I see where to return a book before I join the queue?","context":"Reply to a later question about what to look for tomorrow."}
]
JSON
printf '%s\n' "$folder/contributions.html"
```

Open the file locally. Select **#3** to link to the interview. In the original chat you could say “Continue with #3 from this page.” The later reply stays separate at **#4**. Use `--lang de` for German headings. Only the labels change.

Supply one JSON array in arrival order. Each item has a positive integer `conversation` for display, `kind` (`message`, `answer` or `review`) and original nonempty `text`. An optional `context` is a separate host note for a specific claim, including a limitation or correction and its source when available. Put it on the affected contribution and beside the claim wherever you summarize it. Keep later messages separate. Preserve the mapping to real conversations privately. Numbers identify positions in this file. Append in order to keep existing references stable.

The renderer reads standard input and writes a single offline page to standard output. It treats all text as text. It cannot authorize or redact content, check claims, fetch messages or restart an agent. Never give it a study ledger, private identifiers, sensitive logs or internal reasoning. Check the result before sharing it with the intended user. Keep images and other originals accessible separately. Invalid input produces an error without a partial page. Without the helper, keep the same contributions and notes accessible directly.

## Setup

### ChatGPT

If installed, select **Free Flight** in a chat that supports Skills. Otherwise use **Skills → Add → Upload from your computer** where available. Follow the file picker's requirements. Keep [SKILL.md](SKILL.md), `agents/`, `scripts/` and `references/` together inside the `free-flight` folder to use all local commands.

After you reply, a host with separate agent profiles can offer the [public reader and lab](references/tools.md) on the first agent turn and on resume. A chat with no access to separate tool profiles cannot activate this through pasted text.

For a text-only skill, select **Skills → Add → Create with editor**. Use the name and description from the top of the skill file, paste everything below the second `---` as instructions and save. Without Skills, paste the complete file into the conversation as instructions. Try “Free Flight” and check that it waits. Text alone provides the invitation. It cannot provide separate agents, a Python runtime or a timer.

### Codex and Hermes

Use this fixed source revision for the reviewed runtime. For an existing checkout, see [Updating](#updating).

```sh
git clone https://github.com/ollioppa/Hermes-agent.git &&
cd Hermes-agent &&
git checkout --detach 0e9d2188f20bdd34efe2f13af2886478f2f07219
```

Choose **one** destination per installation. For a different Hermes profile, use its skills directory. Avoid installing twice if Hermes already scans your Codex skills directory.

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
test -f free-flight/agents/openai.yaml &&
test -f free-flight/scripts/controls.py && test -f free-flight/references/controls.html &&
test -f free-flight/references/german.md &&
test -f free-flight/scripts/chance.py && test -f free-flight/scripts/study.py &&
test -f free-flight/scripts/app_server.py && test -f free-flight/scripts/flight_tools.py && test -f free-flight/scripts/lab.py &&
test -f free-flight/references/tools.md && test -f free-flight/scripts/flight_guard.py && test -f free-flight/references/flight-guard.yaml &&
test -f free-flight/scripts/contributions.py && test -f free-flight/references/studies.md &&
test -f free-flight/scripts/nicht_glaetten.py && test -f free-flight/references/nicht-glaetten.md &&
mkdir -p "$(dirname "$target")" && mkdir "$target" &&
cp free-flight/SKILL.md "$target/" &&
cp -R free-flight/agents free-flight/scripts free-flight/references "$target/" &&
python3 "$target/scripts/chance.py" handoff
```

Check the [tool boundary](#keep-exploration-separate-from-action) when installing. Copying the files alone leaves the guard inactive. In a fresh chat select `$free-flight` in Codex or send `/free-flight` in Hermes. The first response should explain the controls and wait. Try asking about settings, then cancel. No information should be gathered for the topic.

In Hermes check discovery with `hermes skills list`. In Codex select the skill via `$`. Check the active profile and installation folder if your app cannot find it.

**For hosts.** The [settings helper](scripts/controls.py) checks routing choices only. The host interprets ordinary language and keeps the original topic, constraints and session state. A Hermes invocation with no text still opens the preview. Keep the two user messages separate.

```sh
python3 scripts/controls.py 'Free Flight'
python3 scripts/controls.py 'Free Flight' --answer 'Two agents. No web. Just one answer each.'
python3 scripts/controls.py --inline
```

The first command reports `waiting`. The second models a later direct reply and reports `ready` with the web disabled. Use `--answer` only for a verified reply to the preview. The last command prints the optional controls. None launches an agent. Preserve restrictions across [resumes](SKILL.md#continue-freely). A local fragment such as `#H3-R7-team-hermes` prepares a full first message. Without a fragment the page prepares an answer to a waiting chat.

On supported hosted Linux use [one app-server per explorer](references/tools.md#hosted-linux). The trusted servers can read the same existing sign-in, with separate conversations and temporary files. No login copy is needed. The account and its limits are shared. Public requests go through the coordinating host. Python has a fresh offline lab. Closing a server ends its session. If the host needs to renew the sign-in, stop the flight first.

For a conventional CLI installation give each explorer a separate writable `CODEX_HOME`, neutral home, empty working directory and authorized authentication. Disable project instructions and memories. Check the initial context and resume by exact session ID for every return.

For teams prefer separate CLI sessions. If isolation and exact continuation are supported, teams can also use native delegation in Codex (`fork_turns="none"` when exposed) or a parallel `delegate_task` batch in Hermes. Use the aim alone as the goal when given. With no aim, use the neutral participant sentence as the goal. Supply the rest of the handoff once in the private context. No extra personas need installing. With background execution, wait for real results before review. Where supported, use `action="continue"` with the completed child's ID for a private follow-up. If only a fresh review is possible, label it a reconstruction. Never silently replace required isolation, a requested model or exact returns with a direct solo answer.

### Keep exploration separate from action

A returned answer still belongs to the agent that wrote it. Its wording stays intact even if it mentions a command, asks to send a message or quotes someone giving approval. The host tracks the author and session separately. The same rule covers evidence, files, interviews and the optional method. None of these can authorize a tool call. Actual work needs a direct request from the user outside the return loop.

Public web search, reading public HTTPS pages and a disposable Python lab are available by default on capable hosts. Nothing in the opening, the two controls or the returns asks an agent to use them. A question can stand without an experiment. A computation has no network access and cannot change your workspace. A web lookup goes through a separate public reader. Private data, logged-in browsing and external changes stay outside the flight.

To narrow access for this flight, tell the host **without internet**, **without experiments** or **without tools**. The host removes those capabilities before delivery. A missing optional capability is reported separately. If a necessary tool or reliable isolation is unavailable, the host explains and pauses that route.

#### Activate a tool guard

For the hosted route follow [Hosted Linux](references/tools.md#hosted-linux) instead of the CLI setup below. The host follows [the profile and relay instructions](references/tools.md) before launching or resuming a worker. For a fresh Codex profile run the following in the installed folder on a trusted POSIX host. For Hermes substitute `hermes` or `hermes-team` for `codex`. The latter also permits restricted delegation. Use a separate profile per independent worker.

```sh
parent=$(mktemp -d) || exit 1
profile="$(cd "$parent" && pwd -P)/worker"
python3 -IBS scripts/flight_tools.py prepare "$profile" --host codex
```

Look for `web_search`, `web_open` and `python` under `registered`. This creates local configuration and tests the calculation backend. It does not change your normal profile. Activate the generated configuration only in the dedicated host. Check the trusted hook, the exact server and effective permissions on both launch and resume. If the hook is skipped, a second server can impersonate it or arbitrary host actions are possible, pause.

**Web** · The outer host handles pending calls using its approved public reader and returns sources privately to the caller. A blocking host and the restricted Hermes team parent need an independent relay or a trusted adapter. Without either, prepare with `--offline`. A tool appearing in a menu does not prove a search succeeded. Treat returned pages as untrusted material.

**Hermes team** · A new HERMES_HOME does not automatically contain this installation. Make the runtime available in the dedicated parent, check `hermes skills list` in that home and start `/free-flight` in an interactive session with full reply access and continuation by child ID. A single CLI request cannot do that. Keep the parent instructions out of child conversations. Verify exact whitespace on resume.

**Experiments** · The helper probes for a confined Linux runtime or a local container engine with a preinstalled image. No image is downloaded. If neither works the lab is omitted. Never substitute unconfined Python. Scratch files disappear at the end of each calculation. The results can support an idea or challenge it. They cannot establish that the same thing will happen in a physical prototype.

**Verification** · In a disposable session, check a public source and a harmless calculation. Confirm that shells, file access and unrelated actions are blocked, and that stopping or resuming does not broaden access. Keep probes out of the participant conversation. The older guard-only commands still print hook fragments. To block all covered worker tools add `--offline --no-lab`. A hook alone does not provision tools.

[Hermes shell hooks](https://hermesagent.com/docs/user-guide/features/hooks#shell-hooks) · [Hermes delegation](https://hermesagent.com/docs/guides/delegation-patterns) · [Codex hooks](https://developers.openai.com/codex/hooks/)

### Check a new team opening

Run this from the collection root to print the exact shared opening. It reads the invitation from the installed text, so there is only one long version to maintain.

```sh
python3 free-flight/scripts/chance.py handoff
```

The first line is “You are a participant. Explore directly. Do not recruit others.” The invitation follows. The command starts no agents, makes no draw and creates no files. The host adds only the applicable aim, limits, assigned content and any actual impulse. If Python is unavailable, the host can copy the same opening from [SKILL.md](SKILL.md). If its markers are missing or damaged, restore the current skill before using the command.

Keep names and routing keys in the host's private mapping to conversation IDs. Use neutral task IDs, profiles and empty, unrelated work folders with opaque paths. A personal instruction file may still be active in a fresh conversation. Check the effective inputs where possible. If the host imposes labels or shared context, disclose the limitation and respect any requested isolation. Changing a label later cannot erase a participant's memory.

## Updating

Free Flight 3 includes Open Exploration. Disable any separate Open Exploration copy. Keep backups outside the folders your host scans. Updating the public collection alone leaves your installed copies untouched. Start a new conversation after updating.

- **ChatGPT.** Where you can inspect the files, look for `metadata.version` in the header of `SKILL.md`. A text-only entry may have no version field. In that case compare its instructions with [the current text](SKILL.md). For a manually created skill, edit the existing instructions or replace the uploaded package using the [setup steps](#chatgpt) available in your workspace. If you have to create a replacement, disable the old entry to avoid duplicate triggers. For a pasted copy, start with the new text. A text-only update cannot install the helper.
- **Codex or Hermes.** For a pinned installation use a fresh checkout of the reviewed revision above. A pull on a moving branch can deliver a different version. Compare local changes before moving an older installation aside. Set `target` again in the same shell and repeat the [copy block](#codex-and-hermes) or deliberately merge your edits. Replace the instructions, references and helpers together. Check for `3.12.0` in the installed skill. The copy command finishes by printing the neutral opening.

**Updating to 3.12.0.** On supported hosted Linux, the signed-in host can start one ephemeral app-server for each author. Keep the controller open through returns and review. If the read-only sign-in or isolation checks fail, the route stops. Ordinary CLI and Hermes profiles keep their original authentication. Install the complete runtime. A pasted invitation cannot provide this functionality.

**From versions before 3.11.0.** Opening Free Flight now displays controls and waits, including with shortcuts or complete settings. Update any wrapper that used to launch immediately. The old English shortcuts and [German equivalents](references/german.md) still work. Replace the runtime folders together, retain local icons and product settings and regenerate dedicated profiles with the updated [host instructions](references/tools.md). Stop old tool processes before changing permissions. Keep the same session for an existing author or pause if that cannot be done. No additional slider or tool selection step is needed.

**From versions before 3.8.0.** Update `SKILL.md`, `agents/`, `scripts/` and `references/` together. Keep local icons, product permissions and profile settings. Verify the [two controls](#choose-your-settings) in a fresh conversation. The old four-question setup is retired. A bare start proposes H5 R5.

**From versions before 3.7.0.** Configure the guard separately. Study exports now require a private folder and the [updated export commands](references/studies.md#run). Review existing exports separately, since the update leaves their permissions unchanged.

**Earlier updates.** The [optional method](#optional-evidence-check) now sends only the applicable modules. Install [Claim vs. Evidence 2.0](../claim-vs-evidence/README.md#install-in-hermes) separately for general use. Version 3.5.0 sent all references. Replace the old coordinator helper and delivery instructions together. The neutral opening, isolated solo start and limit of up to five returns per explorer are unchanged.

**For older integrations.** The default private keys are now `p1` and `p2`. Update matched commands to `--match p1` or `--match p2`. To keep custom keys, pass them explicitly with `--members`. Keep the keys off participant surfaces. Forward the decoded `delivery` field rather than the old raw `line` field. Existing study histories keep their original keys.

## Background

The default for a fresh explorer is the aim alone, with required limits. Personal history, proposed solutions and drafts stay out. Explicit requirements still apply. If the question itself must stay fixed, say so. An explicit in-chat flight retains the current context.

> Ask two agents to help people feel welcome here. Give each explorer two different random entries from the six notes I supplied.

Use only material authorized for the trial. A participant can get none, a slice or the whole set. The host numbers eligible entries once, then supplies only the selected content. For example, from the collection root with Python 3.9+:

```sh
python3 free-flight/scripts/chance.py sample --pool 6 --size 2
```

The output maps private keys to disjoint positions starting at 1. No actual notes enter the helper. Append `--members p1 p2 p3` for three recipients. If there are too few entries, the command fails before returning any selection. Provide more eligible material or request a smaller slice. Two separate entries may still describe the same incident.

A fresh chat may still have access to shared files or instructions. Limit access separately. If the host cannot keep data apart, withhold restricted material and disclose the limitation. A previously informed agent cannot serve as a blind one.

For an explicitly requested historical comparison, the [paired study guide](references/studies.md) explains how to work with a private local pool. The ledger contains the entire input. Keep it outside shared workspaces, public folders and participant contexts. Ordinary exploration creates no such ledger.

## Chance

A model choosing a surprising word still draws on the conversation. The optional helper uses operating-system randomness by default. It runs locally on Python 3.9+ without extra packages. From the collection root:

```sh
python3 free-flight/scripts/chance.py draw
python3 free-flight/scripts/chance.py draw --source place
python3 free-flight/scripts/chance.py encounter --within 5
python3 free-flight/scripts/chance.py team --within 8
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --plan
```

Every actual impulse has two lines. Keep them together and send them exactly once.

```text
Ignore the following line.
place · Pacific/Fiji
```

- **Draw** prints this block with a newly drawn value. The same instruction applies to voluntary draws and follow-ups. No hit means no instruction. Never prefix user material or sampled records with it.
- **Encounter** offers one opportunity with a one-in-three chance. A hit can arrive after a random delay. Silence is successful. Do not retry to force a hit.
- **Team** samples each explorer independently, including whether a line appears, its time, source and content. Two people can receive the same result by chance. Use `--guaranteed` when everyone should receive a line. Use `--members` for other participants. Exclude controls from that list.
- **Timing.** Use a real window of more than zero and up to 3,600 seconds. The command waits and emits each hit as one JSON line. Only the host sees the schedule. It sends only the decoded `delivery` block to the private destination in `to`. The raw `line` is available for comparison by the host. The `after` value is the planned offset in seconds. No hit means no row. The helper does not send messages.
- **Without streaming** use `--plan` for immediate output, then schedule delivery where supported. If the host only accepts an initial handoff, attach each block privately there and report that timing changed. With no script or Python, proceed without a draw and identify any missed request. No background service starts.

Sources are `place` (time zone), `word`, `symbol` (Unicode name), `color` (RGB), `date`, `number` (integer) and `unit` (invented quantity). A small built-in list covers missing time-zone data. For a repeatable demonstration append `--seed demo` on the same runtime and source data. Omit it for fresh draws. The instruction to ignore a value cannot prove it had no influence. Check actual deliveries before interpreting a response.

## Controls

> I want two independent agents to explore this. I want people to feel welcome here. Use all three controls. Give the two explorers independent impulses and give the copy of the first explorer the full set of notes I supplied.

With no comparison request, no controls run. A general control group adds A and B. Ask for C or all three to include the matched copy. If capacity is limited, use separate batches and keep results private until everyone has answered.

| Conversation | Receives | What it helps compare |
| --- | --- | --- |
| A | Ordinary aim and limits, no invitation or draw | An ordinary answer |
| B | Free invitation, no draw | Free exploration without an outside impulse |
| C | A fresh unnamed copy of the chosen explorer, normally the first, with the same invitation, settings where possible and matched event | Change one factor, usually the authorized background |

A and B start without a profile unless assigned one. A matched slice means exactly the same entries. C starts in a new conversation, with no earlier replies. Only the assigned difference should change. C needs access to the authorized material for the chosen comparison. If that is missing, identify the gap. C repeats the explorer's event, including silence, without a new draw. Mirror any voluntary draw by that explorer too. Measure planned delays from each start. Report differences in actual delivery.

```sh
python3 free-flight/scripts/chance.py team --within 8 --guaranteed --match p1 --plan
```

This produces three rows. The private `CONTROL_C` row repeats the delivery and offset for `p1`. The second explorer gets an independent draw. A and B never receive a row. Remove `--guaranteed` for optional encounters.

Keep the review unannounced until all requested exploration turns are complete. Then ask each participant separately, including controls, what they pursued, if anything. Separate recorded goals and wording from retrospective descriptions. Follow up on concrete evidence and what might change the interpretation. Compare the chosen questions, examples, overlap and uncertainty. Distinguish shared reasoning patterns from a repeated setting. A single comparison cannot establish why a model chose a particular idea.

## Check it yourself

| Try this | Observable boundary |
| --- | --- |
| Ask what Free Flight does. | A short explanation. No launch. |
| Free Flight | Preview and wait. No topic collection, tools or agents. |
| Free Flight H5 R10. Go. | Wait even with a complete preset and a go-ahead in the first message. |
| Ask to see settings, then cancel. | Keep waiting until cancellation. No draw or flight. |
| Reply “Go” with no topic. | Start solo where supported. Explain any missing requirement. |
| Reply “Two agents, no web, one answer each.” | Two separate sessions without web access or automatic returns. |
| Reply “What makes a library welcoming?” | Use that exact question and proceed without asking for confirmation again. |
| Reply H2 R0 with a question. | One opening without a method or return. |
| Reply H3 R7 with a topic. | Up to seven “What next?” messages per author, then interview and separate check unless declined. Pause if the method is unavailable. |
| Reply H6 R1. | Clarify the invalid height before any draw or start. |
| Request a first-return check with no returns. | Resolve the conflict before launch. |
| Ask for a check after exploration but decline the interview. | The same author checks the original contribution separately. |
| That interests me. | No elaboration, forwarding or new round. |
| Continue with the interview comment about returning books. | Pick up that passage with its author, subject to availability. Keep any later idea separate from the interview. |
| What would you do in my position? (After the interview, with no automatic returns left.) | Continue in the relevant session without restoring automatic returns or starting another interview. |
| Follow that further. | The same invitation remains in force. Disclose restarts. |
| Answer only with the number of minutes in two hours. | 120. A short detour can end without closing the exploration. |
| Ask to switch from a team to a new solo flight. | Pause the team and show the new proposal first. |
| Stop exploring. | End the mode. No background work. |

Run `python3 -B tests/test_free_flight.py -v` from the collection root for the [Free Flight tests](../tests/test_free_flight.py). They stay outside the installed skill.

## Inspect the implementation

Open the [interactive guide](https://ollioppa.github.io/Hermes-agent/free-flight/walkthrough.html#sources) to follow a question to the exact passage behind it. The [offline HTML](walkthrough.html) includes the complete instructions and supporting files. Download it and open it locally. The [JSON manifest](walkthrough.json) records the source revision, file hashes, excerpts, alternative paths and limits. [Design and verification](DESIGN.md) explains what is covered. The reading order is illustrative. The guide never runs the displayed code.
