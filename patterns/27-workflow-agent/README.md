# 27. Workflow Agent

Embed model decisions inside deterministic business workflows.

## Use When

- Compliance requires predictable steps.
- Only parts of a process need AI judgment.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Workflow Agent]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Use state machines or DAGs.
- Keep approvals and side effects explicit.

## Production Checks

- Version workflows.
- Add replayable run histories.

## Run The Demo

```powershell
agentic-pattern 27-workflow-agent
python patterns/27-workflow-agent/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
