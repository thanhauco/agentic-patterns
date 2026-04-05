# 22. Code Agent

Inspect code, plan edits, apply changes, run tests, and iterate from failures.

## Use When

- Tasks require repository context.
- Tool use and verification are essential.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Code Agent]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Separate read, edit, and verify phases.
- Keep patches small.

## Production Checks

- Sandbox commands.
- Never hide failing verification.

## Run The Demo

```powershell
agentic-pattern 22-code-agent
python patterns/22-code-agent/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
