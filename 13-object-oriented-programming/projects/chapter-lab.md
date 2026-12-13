# Project Lab — Inventory Domain Model

Build a small inventory domain model with Product, StockItem and InventoryService.

Requirements: immutable value objects for identifiers/prices; mutable aggregate state behind methods; explicit invariants for quantities; composition for collaborators; typed public methods; domain-specific exceptions; unit tests for valid and invalid transitions.

Milestones: identify entities/value objects → define invariants → implement domain behavior → test state transitions → document design decisions.

Acceptance: no public mutable internals, clear ownership, high cohesion, deterministic tests and explanation of composition/inheritance trade-offs.