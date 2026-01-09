# Infrastructure

Production agent systems should be treated as distributed systems around model calls.

## Runtime Building Blocks

- API gateway for identity, authorization, request shaping, and rate limits.
- Queue or event bus for asynchronous and long-running work.
- Durable state store for checkpoints, plans, approvals, and run status.
- Object storage for artifacts, reports, screenshots, and trace payloads.
- Secret manager for model and tool credentials.
- Sandbox for code execution, browser automation, and computer-use workflows.
- Policy service for tool permissions, data boundaries, and approvals.

## Deployment Tiers

- Local learning: one Python process and mock model.
- Team service: API plus workers, database, object store, and trace sink.
- Enterprise platform: tenant isolation, central policy, audit, billing, and marketplace governance.
