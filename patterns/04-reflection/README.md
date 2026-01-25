# 04. Reflection

Ask the model to inspect its own output, identify weaknesses, and produce an improved version.

## Use When

- Quality improves with critique.
- The task is subjective or underspecified.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Reflection]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Separate draft, reflection, and final prompts.
- Ask for actionable defects, not vague judgment.

## Production Checks

- Cap reflection loops.
- Track whether reflection actually improves eval scores.

## Run The Demo

```powershell
agentic-pattern 04-reflection
python patterns/04-reflection/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
