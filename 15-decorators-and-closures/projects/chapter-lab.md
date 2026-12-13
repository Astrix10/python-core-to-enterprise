# Project Lab — Observable Function Toolkit

Build reusable decorators for timing, bounded retry and call counting.

Requirements: preserve metadata with functools.wraps; support positional and keyword arguments; define retryable exceptions explicitly; avoid retrying programmer errors; use ParamSpec/TypeVar where practical; test normal returns, exceptions and decorator stacking.

Milestones: wrapper contract → metadata preservation → timing/counting → bounded retry → type and behavior tests.

Acceptance: transparent call semantics, deterministic tests, documented side effects and no hidden infinite retry.