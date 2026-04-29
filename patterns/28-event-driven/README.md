# 28. Event Driven

Trigger agents from queues, webhooks, schedules, or stream events.

## Use When

- Work arrives asynchronously.
- The system should scale with event volume.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Event Driven]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Define event schemas.
- Make handlers idempotent.

## Production Checks

- Use dead-letter queues.
- Track event lag and retries.

## Run The Demo

```powershell
agentic-pattern 28-event-driven
python patterns/28-event-driven/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
