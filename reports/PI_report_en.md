# Multi-Task Text Utility – Report

## Architecture Overview
This app provides structured JSON answers for support queries using OpenAI’s ChatCompletion API.
Each run records metrics (tokens, latency, cost) for monitoring. Optional moderation prevents unsafe input.

## Prompt Engineering Technique
Technique: **Instruction-based structured prompting**.
Chosen for:
- Reliability: JSON schema ensures downstream parsing.
- Simplicity: avoids complex few-shot or CoT approaches.
- Low latency (~1s typical).

Excerpt:
> "Always return valid JSON with fields: answer, confidence, actions."

## Metrics Summary
| Metric | Example |
|---------|----------|
| Prompt tokens | 120 |
| Completion tokens | 60 |
| Total tokens | 180 |
| Latency (ms) | 950 |
| Cost (USD) | 0.00011 |

## Trade-offs
| Decision | Benefit | Drawback |
|-----------|----------|-----------|
| JSON enforced | Stable output | Must handle parsing errors |
| Moderation | Safety | Slight delay |
| Simple instruction | Fast | Less creative flexibility |

## Improvements
- Add retry logic for malformed JSON
- Integrate with FastAPI endpoint
- Visualize metrics over time
