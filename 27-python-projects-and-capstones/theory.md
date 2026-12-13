# Python Projects and Capstones — Advanced Theory

## From requirements to design
Translate a vague request into actors, use cases, data contracts, constraints and acceptance criteria. Identify non-functional requirements such as performance, reliability, security, portability and operability.

## Architecture
Separate domain rules from adapters such as CLI, filesystem and external processes. Define module boundaries around cohesive responsibilities. Keep dependencies pointing inward toward stable domain policy. Use dependency injection for clocks, storage and other nondeterministic collaborators.

## Delivery practices
Build incrementally with vertical slices. Maintain a runnable main branch, automated tests, formatting/type checks and useful documentation. Use version control with small reviewable commits. Record architectural decisions and trade-offs.

## Reliability and operations
Define error taxonomy, logging policy, configuration strategy, resource limits and graceful shutdown. Design retries around idempotency. Avoid secrets in source or logs.

## Capstone quality
A project is not complete merely because it runs locally. It should be installable, testable from a clean environment, documented, observable and resilient to invalid inputs. Include reproducible setup and a demonstration workflow.