# Decorators and Closures — Complete Question Bank

## Beginner
1. What is a closure?
2. What is a decorator?
3. When is @ syntax applied?
4. What does functools.wraps preserve?
5. What is a decorator factory?

## Intermediate
1. Explain late binding.
2. Compare closure state with object state.
3. Explain decorator application order.
4. How do wrappers accept arbitrary arguments?
5. Why preserve __wrapped__?

## Advanced
1. Type a decorator with ParamSpec/TypeVar.
2. Design a retry decorator with bounded attempts.
3. Preserve exceptions and return semantics.
4. Explain descriptor interaction with method decorators.
5. Identify when explicit composition is clearer.

## Output prediction
For @outer above @inner, the resulting function is outer(inner(original)).

## Scenario
A decorator changes the callable signature and hides exceptions. Redesign it to preserve metadata and explicit error behavior.

See [worked answers](answers-and-explanations.md).