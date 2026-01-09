# Observability

Agent traces should explain what happened, why it happened, what it cost, and how to replay or debug it.

## Event Types

- `run.started`
- `model.called`
- `tool.called`
- `memory.read`
- `memory.write`
- `retrieval.search`
- `human.approval.requested`
- `checkpoint.saved`
- `evaluation.scored`
- `run.completed`

## Minimum Fields

- run_id, step_id, parent_step_id
- actor, pattern, model, tool
- input_hash, output_hash
- latency_ms, token_count, estimated_cost
- status, error_type, retry_count
