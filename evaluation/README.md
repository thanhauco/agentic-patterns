# Evaluation

Evaluate agentic systems at the workflow level, not only by final-answer similarity.

## Score Dimensions

- Task success
- Groundedness and citation quality
- Tool selection accuracy
- State and memory correctness
- Safety and policy compliance
- Cost and latency
- Recovery after failure

## Evaluation Loop

1. Build small golden tasks.
2. Add adversarial and ambiguous cases.
3. Run every pattern variant against the same rubric.
4. Inspect traces for avoidable tool calls and hidden failures.
5. Promote only prompts, policies, models, or tools that improve aggregate score.
