# Glee-fully Toolbox

Seven skills for everyday life, rebuilt from the 42 Glee-fully Tool-ettes. Install one plugin, say what you need in plain words, and your assistant opens the right part of the Toolbox.

| Skill | What it helps with |
| --- | --- |
| Discovered Careers | Résumés, cover letters, LinkedIn copy, role comparisons and an application log |
| Treasured Finds | Books, seasonal decor, hidden gifts, candles, bottles, craft supplies and handbags |
| Tasty Tracker | Recipes, menus, pantry balances, shopping lists and taste profiles |
| Traveler's Guide | Itineraries, detours, dream trips, journals and keepsakes |
| Organized Life | Tasks, bills, gift plans, schedules, a family status board and local selling |
| Healthy Bee-ing | Symptom notes, sleep and stress, meal logs, medication lists and midlife tracking |
| Identity Known | Animals, buildings, landmarks, screenshots, patterns, crafts and loose parts |

## Install

**Claude Code**

```bash
claude plugin marketplace add OKHP3/glee-fullytools-foundry
claude plugin install glee-fully-toolbox@glee-fully
```

**Codex**

```bash
codex plugin marketplace add OKHP3/glee-fullytools-foundry
```

Then choose Glee-fully Toolbox in the plugin list. This route follows OpenAI's plugin documentation and hasn't been tested here yet.

**Any assistant that reads Agent Skills**

Copy the folders you want from [skills](skills/) into the place your assistant looks for skills. Each folder works by itself.

Adding the marketplace copies this whole repository, which is large because it keeps the source files from all 50 former GPT repositories. Copying the skill folders is the lighter route.

## What's been checked

The files pass `claude plugin validate` and the Agent Skills reference validator, and the plugin installs in Claude Code from a local copy and straight from GitHub. The [test record](https://github.com/OKHP3/glee-fullytools-foundry/blob/main/products/toolbox-plugin-tests.md) lists the routing and behavior checks and their limits. Version 0.1.1 is an early release for testing. The [53 separate plugins](https://github.com/OKHP3/glee-fullytools-foundry/blob/main/products/workflow-downloads.md) remain available.

Healthy Bee-ing keeps records. It doesn't diagnose, and it isn't a substitute for a clinician or an emergency service.

## Change it

The files under `skills/` and the manifests are generated. Edit a Tool-ette under [capabilities](https://github.com/OKHP3/glee-fullytools-foundry/tree/main/capabilities/) or the [Toolbox settings](https://github.com/OKHP3/glee-fullytools-foundry/blob/main/products/toolbox-plugin.json), then run:

```bash
python scripts/build-toolbox-plugin.py
```

MIT licensed. See [LICENSE](LICENSE).
