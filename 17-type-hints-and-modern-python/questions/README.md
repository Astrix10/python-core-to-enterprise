# Type Hints — Complete Question Bank

## Beginner
1. Are annotations runtime-enforced?
2. Compare Any and object.
3. What does T | None mean?
4. What is a TypedDict?
5. What is a TypeVar?

## Intermediate
1. Compare Protocol and ABC.
2. Explain NewType.
3. What does ParamSpec preserve?
4. Explain generic variance.
5. When is runtime validation still needed?

## Advanced
1. Design a structural repository contract.
2. Type a decorator without losing the callable signature.
3. Explain Python 3.12 type parameter syntax.
4. Avoid Any in an external-data boundary.
5. Explain forward references and annotation evaluation.

## Output prediction
A function annotated -> int can return a string at runtime unless code explicitly validates the value.

## Scenario
A library exposes many Any-typed methods. Improve its API contracts without claiming static annotations validate external input.

See [worked answers](answers-and-explanations.md).