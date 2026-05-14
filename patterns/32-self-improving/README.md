# 32. Self Improving

Use feedback, evaluations, and run history to improve prompts, tools, memory, or policies.

## Use When

- You collect feedback over time.
- There is a measurable success criterion.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Self Improving]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Separate online behavior from offline improvement.
- Review changes before promotion.

## Production Checks

- Use regression suites.
- Track improvement provenance.

## Run The Demo

```powershell
agentic-pattern 32-self-improving
python patterns/32-self-improving/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
