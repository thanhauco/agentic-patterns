# 07. ReAct

Interleave reasoning, tool action, and observation to solve tasks incrementally.

## Use When

- The agent needs tools.
- Observations should change the next step.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[ReAct]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Keep thoughts private in production logs if needed.
- Parse action names and arguments strictly.

## Production Checks

- Limit tool calls.
- Record action/observation pairs.

## Run The Demo

```powershell
agentic-pattern 07-react
python patterns/07-react/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
