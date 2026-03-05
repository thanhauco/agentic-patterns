# 14. Supervisor

Use a controller agent to assign tasks, inspect results, and decide next actions.

## Use When

- You need centralized control.
- Workers should remain narrow.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Supervisor]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Give the supervisor routing and acceptance criteria.
- Keep workers stateless when possible.

## Production Checks

- Log delegation decisions.
- Add escalation paths.

## Run The Demo

```powershell
agentic-pattern 14-supervisor
python patterns/14-supervisor/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
