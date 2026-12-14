# DominoOS: Branch-Orchestrated LifeOps and GPT Build Pipeline

**Status:** Design note, preserved source material. Not a registered capability,
skill or canonical entity.
**Captured:** 2026-06-14 (ChatGPT thread), with a routing addendum dated 2026-06-21.
**Preserved here:** 2026-12-12.
**Source:** Private Notion capture record (title only: "DominoOS, Branch-Orchestrated
LifeOps + GPT Build Pipeline").

DominoOS is an operating model for turning one long, voice-dictated vision into a
structured set of parallel AI workstreams, then merging their outputs back into a
coherent build pack. One root instruction is the first domino. It tips a set of
branches, each with a mission, bounded scope, deliverables, tool lane and handoff
contract. The root thread stays the command bridge and the final integration layer.

The thread's specific use case was Custom GPT and assistant build packs, but the
pattern generalizes to product research, LifeOps tasks, content production, repo
scaffolding, knowledge packaging and recurring automation. That generality is why
it sits here, beside the Organized Life tools.

## Source context

The capture predates the owner's 2026-09-27 direction to move from Custom GPTs to
portable Agent Skills and host adapters (see [AGENTS.md](../../../AGENTS.md)). Its
GPT Builder limits, GPT Store assumptions and execution prompts describe the June
2026 context. They aren't current availability claims or fresh authorization to
run the old plan. Where the note says "GPT build pack", read it today as a skill
or plugin build pack. (Inferred from the capture's own 2026-09-29 source note,
which says unfinished concepts don't need to become GPTs first.)

## How the model came together

The thread built the model in steps. Each one added a layer.

1. **Codex beyond coding.** Codex can run ordinary research tasks, such as price
   comparisons, if the runtime has sanctioned access to the data and the decision
   logic is explicit. Research is I/O-heavy: fresh data, SKU normalization,
   shipping and tax, reviews, return policies and a scoring model for "best". The
   pattern is API-first where possible, web search plus parsing plus scoring for
   prototypes, agentic browsing as a fallback, and a weighted rubric for total
   landed cost, delivery time, warranty, returns and seller reliability.
2. **Dispatch plane and execution plane.** Codex Cloud is repo-first. Codex Local
   (CLI or app) is closer to a coworker model because it works on local folders,
   runs commands, uses skills and supports automations. ChatGPT and Agent Mode are
   the online execution surface. So ChatGPT dispatches, designs, synthesizes and
   merges, and Codex executes scripts, repeatable workflows, automations and
   repo or file operations.
3. **Solo operator mode.** This is a one-person environment with no corporate
   compliance obligations. The thread separated "turning off safety" from running
   an aggressive operating mode: platform safety stays, and the workflow cuts
   friction with assumptions over questions, paste-ready outputs, artifact
   filenames, next actions, branch prompts and explicit tool-lane selection.
   Confirmation stays mandatory for spending money, signing in to accounts,
   sending messages and deleting data. The capture calls this the **Aggressive
   Mode Policy**.
4. **Captain-of-my-life voice dispatch.** The owner issues orders by voice and the
   stack picks the execution lane. Voice dictation feeds a persistent ChatGPT
   Project as the control room; Agent Mode handles online tasks; Codex and Codex
   Automations handle local, scripted or recurring work; scheduled lightweight
   work goes to Tasks or Pulse where it fits; sensitive operations stay
   human-in-the-loop. Dictation beats voice chat for command intake because it
   produces editable text in a tool-capable chat. Voice chat is better for
   discussion and weaker for tool-heavy execution.
5. **Delegated build pipeline.** Dictate the vision, purpose, mission and value of
   an assistant; let agents parse it; generate instructions; locate and prepare
   knowledge files; hand the human the steps the AI can't do in the UI; log the
   lifecycle in the system of record; generate GitHub Copilot prompts for the repo
   and artifact structure; draft LinkedIn, Facebook and Ko-fi posts; script five
   Shorts and two long-form videos; draft updates for the right OKHP3 site
   (overkillhill.com, askjamie.bot or glee-fully.tools); then start research,
   source logging, RAG design, instruction writing and assembly prep. The human
   is the **assembly operator**. The stack preassembles every component.
6. **Subscription utilization.** Use each tool where it's strongest, not where it
   happens to be available (routing table below).
7. **The domino image.** The goal wasn't to build one GPT now. It was a repeatable
   process where the vision fans out into parallel branch threads and merges back.

## The DominoOS pattern

| Element | Role |
|---|---|
| Root thread | Command bridge and integration layer |
| Branch chats | Specialized workstreams, one scoped agent task each |
| Merge prompt | Integration and hardening step |

The mechanism is ChatGPT's branch-in-new-chat: one root context fans out into
specialist contexts, then merges. The capture treats that as a practical,
UI-native multi-agent pattern.

### Default workstreams

| Branch | Workstream |
|---|---|
| A | Spec and UX contract |
| B | Instruction architecture |
| C | Knowledge and RAG design |
| D | QA and red team |
| E | Ops: system of record, GitHub and lifecycle |
| F | Distribution: social, video and website copy |

### Prompt set

The thread produced a **DOMINO DROP** root prompt that generates the branch
prompts, one prompt per branch A through F, and a **MERGE + HARDEN** root prompt
that consolidates branch outputs.

### Handoff contract

Every branch ends with the same five sections, so the merge stays deterministic:

1. Artifacts produced
2. Decisions
3. Open questions and assumptions
4. Next actions
5. Paste-ready blocks

## Tool routing model

| Tool | Lane |
|---|---|
| ChatGPT | Orchestration, branch prompts, synthesis, final build pack |
| Codex | Automation fabric and scripted execution |
| Perplexity | Source scouting, citation mining, freshness checks, competitive comparisons |
| Microsoft 365 Copilot | Office-native polish and transformations in Word, Excel and PowerPoint |
| GitHub Copilot | Repo scaffolding, scripts, CI and artifact templates |
| Notion | System of record, lifecycle registry, artifact ledger and extract management |
| GitHub | Source-of-truth artifact repository |

## Decisions captured

1. Use branch-in-new-chat as the practical parallel-agent mechanism.
2. Keep the root thread as the integration and command layer.
3. Standardize six workstreams, A through F, for repeatability.
4. Use the handoff contract to prevent merge chaos.
5. Use ChatGPT for orchestration and synthesis.
6. Use Codex for execution, scripts, repo work and automations.
7. Use Perplexity for source logs and citation mining.
8. Use Microsoft 365 Copilot for final Word, Excel and PowerPoint polish.
9. Use Notion as the lifecycle registry and GitHub as the source-of-truth
   artifact repository.
10. Don't try to remove guardrails. Define an aggressive operating mode with
    minimal interruption and explicit checkpoints.

## Themes

| Theme | Point |
|---|---|
| Branching as multi-agent orchestration | One root context fans out to specialists and merges back |
| Human as captain and dispatcher | Orders by voice; the human steps in for judgment, credentials, money and final assembly |
| Codex as execution plane | Scripts, scaffolding, automation, file normalization and repeatable research, not just code |
| Assistant creation as product engineering | Instruction architecture, RAG design, QA harness, release notes, lifecycle docs, repo-backed artifacts and launch collateral |
| Tool portfolio governance | Each subscription earns its keep in a defined lane |
| Capture the process of capturing | The workflow only pays off once it's reusable infrastructure in the system of record and GitHub |

## Extract candidates

The capture lists these as reusable pieces. None has been authored as a skill.

| Kind | Candidate |
|---|---|
| Framework | DominoOS root-to-branch orchestration pattern |
| Prompt | DOMINO DROP root prompt |
| Prompt | MERGE + HARDEN integration prompt |
| Framework | ChatGPT as dispatch plane, Codex as execution plane |
| Checklist | Branch handoff contract for deterministic merges |
| Framework | Tool routing model across the solo AI stack |
| Decision | Voice dictation over voice chat for command intake when tools must run |
| Decision | Assistant building as product engineering |

## What isn't preserved here

- **The template pack.** The thread generated a `DominoOS_TemplatePack.zip` in the
  chat sandbox (README, prompt files, a playbook template, a repo structure,
  GitHub Copilot, Microsoft 365 Copilot and Perplexity prompt packs, an artifact
  ledger template and a source log template). The archive isn't in the capture,
  so its contents aren't reproduced here. The prompt names above are all the
  capture records.
- **Prompt text.** The capture names DOMINO DROP, the six branch prompts and
  MERGE + HARDEN but doesn't include their text.
- **Private workshop routing.** A 2026-06-21 addendum refined how captures route
  inside the private system of record. Those internal details stay private.
- **Thread backlink.** The original thread URL was never recorded in the capture.

## Open decisions from the capture

The capture left the home undecided: a standalone `domino-os` repository, a
FoundRy skill or workflow package, or a section inside the shared `skillz`
repository. Its suggested artifact layout was `prompts/domino/`,
`templates/notion/`, `templates/repo/`, `tools/m365/` and `tools/perplexity/`.
This note doesn't settle that. It preserves the design so the decision can be
made from a public record.

## Why a note here and not a new capability

The [migration register](../../../products/migration-map.json) tracks source
movement for capabilities. Its earliest status, `inventoried`, still names a
destination that the plugin packager builds: `--all` packages every register
entry and reads an authored `skills/<productId>/SKILL.md`. DominoOS has no source
repository, skill or evaluation, so a register entry would be a placeholder
that breaks packaging. A new Tool-ette would also imply a canonical entity,
which needs a registry clause the owner hasn't declared (inferred from the canon
rules in AGENTS.md). A design note beside
Organized Life keeps the material public and findable without claiming a
product that doesn't exist yet.

[Organized Life](../) · [All capabilities](../../)
