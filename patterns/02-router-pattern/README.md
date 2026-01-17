# 02. Router Pattern

Classify intent and send work to the best specialized handler, prompt, model, or agent.

## Use When

- Requests fall into recognizable categories.
- Specialized handlers outperform one large prompt.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Router Pattern]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Keep routing labels explicit.
- Log confidence and fallback decisions.

## Production Checks

- Measure misroute rate.
- Provide a safe default route.

## Run The Demo

```powershell
agentic-pattern 02-router-pattern
python patterns/02-router-pattern/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
