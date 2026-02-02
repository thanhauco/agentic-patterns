# 06. Self Consistency

Generate multiple candidate answers and choose the most consistent or highest-scoring result.

## Use When

- Reasoning may vary between samples.
- Cost of extra samples is acceptable.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Self Consistency]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Use independent samples.
- Vote on normalized answers or rubric scores.

## Production Checks

- Monitor cost multiplier.
- Prefer smaller ensembles when confidence is high.

## Run The Demo

```powershell
agentic-pattern 06-self-consistency
python patterns/06-self-consistency/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
