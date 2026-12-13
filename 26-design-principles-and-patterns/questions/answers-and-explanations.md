# Design Principles and Patterns — Questions and Worked Answers

## Beginner
1. **Cohesion:** how strongly a module's responsibilities belong together.
2. **Coupling:** how much one component depends on another's details.
3. **Composition:** build behavior by delegating to collaborators.

## Intermediate
4. **Strategy:** encapsulates interchangeable behavior behind a common contract.
5. **Adapter:** translates one interface into another.
6. **Decorator:** wraps an object/callable to add behavior while preserving a usable contract.
7. **Dependency inversion:** high-level policy depends on abstractions, not low-level details.

## Advanced
8. **Liskov substitution:** subtypes must preserve behavioral expectations of the base contract.
9. **Interface segregation:** consumers should not depend on methods they do not use.
10. **Pattern overuse:** adds indirection without reducing meaningful change cost.

## Worked solution
Implement Strategy as a callable when behavior is simple. Introduce a Protocol or class only when the contract has multiple operations/state or benefits from explicit naming. Inject the strategy rather than branching throughout business logic.

## Exercises
Refactor conditionals into Strategy; add an Adapter; test substitution behavior; inject a clock/repository; compare function-based and class-based approaches.