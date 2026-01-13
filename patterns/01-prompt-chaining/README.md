# 01. Prompt Chaining

Break a task into sequential prompts where each step consumes the previous step's output.

## Use When

- The task has stable intermediate artifacts.
- Each step can be tested independently.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Prompt Chaining]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Name every step and define its input/output contract.
- Validate intermediate results before continuing.

## Production Checks

- Trace every chain step.
- Add retries at step boundaries, not around the whole chain.

## Run The Demo

```powershell
agentic-pattern 01-prompt-chaining
python patterns/01-prompt-chaining/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
