# Design Principles and Patterns — Worked Solution Guide

Start by identifying what varies. If only one operation varies, a callable strategy may be sufficient. If the contract has multiple operations or state, define a Protocol or ABC. Inject collaborators at composition boundaries. Use Adapter to translate an external API and test with a fake implementation.

Check Liskov substitution through behavior: every implementation must honor the same preconditions, postconditions and invariants. Do not introduce a pattern without a concrete change-cost benefit.