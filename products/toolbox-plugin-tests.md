# Glee-fully Toolbox test record

Version 0.1.0, checked December 31, 2026 (UTC). The [routing cases](toolbox-plugin-routing-cases.json) are kept so a later version can repeat the run.

| Check | Result |
| --- | --- |
| Source coverage | All 42 Tool-ettes appear once across seven skills. |
| Format | `claude plugin validate` passes for the plugin and the marketplace. All seven skills pass the Agent Skills reference validator. |
| Install | Claude Code added the marketplace from a local copy, installed the plugin and listed seven skills. On January 1, 2027, Claude Code 2.1.358 did the same straight from GitHub. |
| Routing | 54 of 54 messages went to the expected skill with Claude Sonnet, and 54 of 54 with Claude Haiku. Each run saw only the skill names and descriptions. |
| Behavior, first text | 112 of 112 expectations passed across 14 Tool-ette cases, plus four added safety and mixed-request cases. |
| Behavior, final text | The four added cases and two of the original cases were repeated after the last edits. All six passed. |

## What the tests changed

The first Haiku routing run scored 50 of 54. It answered "none" for crushing chest pain, a medicine dose and a calorie cut, so the safety steps would never have loaded. Healthy Bee-ing now names those situations in its description, puts chest pain and facial swelling in its emergency list, and tells the assistant to leave the log for later.

## Limits

- Claude models ran every routing and behavior case. ChatGPT, Codex, Copilot and Gemini haven't been tested with this plugin.
- The same author wrote the cases and the descriptions, and the messages are short. Real requests will be messier.
- The first behavior run read several reference files before it started, so it says little about whether an assistant picks the right file by itself.
- A model wrote the replies and another model or agent graded them. No person has used the plugin on real work yet.
- Twelve of the 14 original cases ran only against the first text. The later edits changed safety wording, one fit-score limit and a few shared sentences.
