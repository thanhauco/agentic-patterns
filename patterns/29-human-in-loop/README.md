# 29. Human in Loop

Ask a human to approve, correct, or provide missing judgment at important points.

## Use When

- Risk is high.
- Human preferences or authority are required.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Human in Loop]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Ask precise questions.
- Resume cleanly after human input.

## Production Checks

- Record approvals.
- Escalate on timeout.

## Run The Demo

```powershell
agentic-pattern 29-human-in-loop
python patterns/29-human-in-loop/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
