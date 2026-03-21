# 18. Debate

Use adversarial or structured discussion to surface assumptions and improve decisions.

## Use When

- Tradeoffs matter.
- You need stronger reasoning before action.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Debate]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Assign positions and evidence requirements.
- End with a judge or rubric.

## Production Checks

- Limit rounds.
- Avoid optimizing for rhetorical style over correctness.

## Run The Demo

```powershell
agentic-pattern 18-debate
python patterns/18-debate/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
