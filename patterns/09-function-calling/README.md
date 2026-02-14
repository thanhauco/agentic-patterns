# 09. Function Calling

Expose typed functions so the model returns structured invocations rather than free text.

## Use When

- You need schema-valid arguments.
- Tools are stable and versioned.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Function Calling]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Use JSON schemas.
- Treat model arguments as untrusted input.

## Production Checks

- Version function contracts.
- Reject invalid payloads before execution.

## Run The Demo

```powershell
agentic-pattern 09-function-calling
python patterns/09-function-calling/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
