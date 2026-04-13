# 24. Computer Use

Operate a desktop or remote environment through screen, keyboard, and mouse actions.

## Use When

- The target has no API.
- Tasks span multiple desktop apps.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Computer Use]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Use visual grounding.
- Confirm destructive actions with a human.

## Production Checks

- Run in isolated environments.
- Record action traces.

## Run The Demo

```powershell
agentic-pattern 24-computer-use
python patterns/24-computer-use/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
