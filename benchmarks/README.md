# Benchmarks

Benchmarks compare pattern variants under realistic quality, cost, latency, and reliability constraints.

## Metrics

- Success rate
- Mean and p95 latency
- Tool calls per run
- Tokens per successful task
- Cost per successful task
- Recovery rate after injected failure

## Suggested Matrix

| Variant | Quality | Cost | Latency | Reliability |
|---|---:|---:|---:|---:|
| Single prompt | baseline | low | low | low |
| Prompt chain | medium | medium | medium | medium |
| Planner executor | high | medium | medium | high |
| Multi-agent | variable | high | high | variable |
