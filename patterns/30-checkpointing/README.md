# 30. Checkpointing

Persist agent state so runs can pause, resume, replay, or recover after failure.

## Use When

- Tasks are long-running.
- Failures should not lose progress.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Checkpointing]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Serialize state at meaningful boundaries.
- Make checkpoints schema-versioned.

## Production Checks

- Test resume paths.
- Keep sensitive data out of raw checkpoints.

## Run The Demo

```powershell
agentic-pattern 30-checkpointing
python patterns/30-checkpointing/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
