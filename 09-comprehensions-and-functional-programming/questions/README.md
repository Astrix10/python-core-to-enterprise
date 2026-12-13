# Comprehensions and Functional Programming — Complete Question Bank

## Beginner
1. Compare list, set and dictionary comprehensions.
2. What is a generator expression?
3. What does lambda allow?
4. What does any/all return?
5. Why does a generator become exhausted?

## Intermediate
1. Compare eager and lazy evaluation.
2. Explain map/filter in Python 3.
3. Rewrite nested loops without harming readability.
4. Explain side effects in generator pipelines.
5. When is reduce less readable than sum or a loop?

## Advanced
1. Design a streaming transformation with bounded memory.
2. Compose higher-order functions with typed contracts.
3. Explain one-shot iterator ownership across API boundaries.
4. Analyze exception timing in lazy pipelines.
5. Define a pure core and imperative shell.

## Output prediction
Predict the output of consuming one value from a generator before converting the remainder to list.

## Scenario
A transformation pipeline builds four large intermediate lists and exhausts a database cursor twice. Design a lazy, single-pass solution.

See [worked answers](answers-and-explanations.md).