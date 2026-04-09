# 23. Browser Agent

Navigate web pages, read state, operate controls, and extract information.

## Use When

- Work happens in a browser UI.
- APIs are unavailable or insufficient.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Browser Agent]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Prefer semantic selectors.
- Wait for page state, not arbitrary sleeps.

## Production Checks

- Mask secrets and PII.
- Capture screenshots on failures.

## Run The Demo

```powershell
agentic-pattern 23-browser-agent
python patterns/23-browser-agent/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
