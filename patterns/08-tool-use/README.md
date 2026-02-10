# 08. Tool Use

Let an agent invoke external capabilities such as search, ticketing, databases, or code execution.

## Use When

- The model needs current data or side effects.
- A deterministic API can do part of the work.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Tool Use]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Describe tool affordances clearly.
- Validate tool inputs and outputs.

## Production Checks

- Apply least privilege.
- Add audit logs for every side effect.

## Run The Demo

```powershell
agentic-pattern 08-tool-use
python patterns/08-tool-use/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
