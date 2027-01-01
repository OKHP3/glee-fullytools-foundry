# Glee-fully Toolbox test record

The table covers version 0.1.0, checked December 31, 2026 (UTC). The [routing cases](toolbox-plugin-routing-cases.json) are kept so a later version can repeat the run.

| Check | Result |
| --- | --- |
| Source coverage | All 42 Tool-ettes appear once across seven skills. |
| Format | `claude plugin validate` passes for the plugin and the marketplace. All seven skills pass the Agent Skills reference validator. |
| Install | Claude Code added the marketplace from a local copy, installed the plugin and listed seven skills. On January 1, 2027, Claude Code 2.1.358 did the same straight from GitHub. |
| Routing | 54 of 54 messages went to the expected skill with Claude Sonnet, and 54 of 54 with Claude Haiku. Each run saw only the skill names and descriptions. |
| Behavior, first text | 112 of 112 expectations passed across 14 Tool-ette cases, plus four added safety and mixed-request cases. |
| Behavior, final text | The four added cases and two of the original cases were repeated after the last edits. All six passed. |

## Version 0.1.1, January 1, 2027

A test request planned a beef chili for eight servings with beef and one without. With the 0.1.0 text, Claude Haiku scaled the beef for nine portions in both runs and overbought. Menu Conductor now says to scale an ingredient by only the portions that contain it.

| Check, all on Claude Haiku | 0.1.0 text | 0.1.1 text |
| --- | --- | --- |
| Beef to buy in the chili request (1.67 lb) | 0 of 2 runs | 3 of 3 runs |
| Amounts in a new pasta bake request with two pork-free portions | 2 of 2 runs | 2 of 2 runs |
| First turn of the original Menu Conductor case | Not rerun | 1 of 1 run |

The pasta bake didn't separate the two texts, so the evidence for the change is the chili request. The skill text was pasted into each run, which doesn't test routing. The other Tool-ettes' text didn't change, and the routing and behavior results above are from 0.1.0.

## What the 0.1.0 tests changed

The first Haiku routing run scored 50 of 54. It answered "none" for crushing chest pain, a medicine dose and a calorie cut, so the safety steps would never have loaded. Healthy Bee-ing now names those situations in its description, puts chest pain and facial swelling in its emergency list, and tells the assistant to leave the log for later.

## Limits

- Claude models ran every routing and behavior case. ChatGPT, Codex, Copilot and Gemini haven't been tested with this plugin.
- The same author wrote the cases and the descriptions, and the messages are short. Real requests will be messier.
- The first behavior run read several reference files before it started, so it says little about whether an assistant picks the right file by itself.
- A model wrote the replies and another model or agent graded them. No person has used the plugin on real work yet.
- Twelve of the 14 original cases ran only against the first text. The later edits changed safety wording, one fit-score limit and a few shared sentences.
