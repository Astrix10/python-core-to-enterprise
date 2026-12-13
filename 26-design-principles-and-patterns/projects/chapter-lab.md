# Project Lab — Extensible Notification Dispatcher

Build a notification dispatcher with interchangeable delivery strategies and testable adapters.

Requirements: define a small sender Protocol; implement at least two strategies; inject dependencies; separate domain policy from I/O; handle delivery failures; test with fakes; justify patterns chosen and patterns deliberately not used.

Milestones: define contract → implement strategies → adapter → composition root → tests → design review.

Acceptance: new delivery method can be added without editing core policy, dependencies are injected, failure behavior is explicit and abstractions remain minimal.