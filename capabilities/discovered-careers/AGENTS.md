# Discovered Careers: agent guide

This guide covers `capabilities/discovered-careers/`. The repository root [AGENTS.md](../../AGENTS.md) and the [migration contract](../../products/README.md) still apply.

## Where to work

This directory is the editing authority for Discovered Careers and its six Tool-ettes. The former standalone repositories were retired on November 24, 2026.

| Path | What it holds | Edit it? |
|---|---|---|
| `skills/discovered-careers/` | Portable Agent Skill for the branch | Yes |
| `plugin/` | Plugin package and release metadata | Yes, following the packaging rules |
| `evals/` | Evaluation cases | Yes |
| `resume-builder/`, `resume-customizer/`, `career-fitness/`, `letter-composer/`, `blinkin-tuner/`, `career-seeker/` | One Tool-ette each, with its own `product.json` | Yes, outside each `source/` |
| `source/` | Imported snapshot of the former repository | No. It is pinned by `product.json` |
| `product.json` | Source and destination pins | Only with a reviewed source change |

The Resume Builder and Resume Customizer imports are sanitized snapshots. Their `product.json` files and the [migration register](../../products/migration-map.json) hold the pins.

## Reading the imported guide

[`source/AGENTS.md`](source/AGENTS.md) is preserved as imported. Read it as history. It differs from the current layout in these ways:

- It names the former repositories as related repositories. Use the Tool-ette directories here.
- Its repository map lists four kinds of local skill. `source/.agents/skills/` holds 46 skill folders (counted December 31, 2026), covering brand and Glee-fully authoring, Custom GPT building and conversion, process analysis, thread extraction, repository upkeep and skill management.
- Its repository map leaves out `source/docs/thread-closeouts/`.
- Its validation section describes the old repository. Use this repository's checks.

## Working rules

- Label planned behavior and historical pulsebook claims as planned or historical.
- Keep standalone punchy lines when editing product copy.
- Do not use em dashes in new content.
- Keep real employer names, personal resume data and private links out of this public directory.
