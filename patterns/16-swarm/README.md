# 16. Swarm

Let peer agents coordinate through local rules and shared state without a single controller.

## Use When

- Exploration benefits from parallel diversity.
- Central orchestration is too rigid.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Swarm]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Use simple local rules.
- Share only compact signals.

## Production Checks

- Bound concurrency.
- Prevent duplicate work.

## Run The Demo

```powershell
agentic-pattern 16-swarm
python patterns/16-swarm/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
