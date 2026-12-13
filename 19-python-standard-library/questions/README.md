# Standard Library — Complete Question Bank

## Beginner
1. What does Counter provide?
2. When is deque appropriate?
3. What is itertools?
4. What is logging?
5. What is pathlib?

## Intermediate
1. Compare monotonic and wall-clock time.
2. Explain aware vs naive datetime.
3. Compare defaultdict and dict.get.
4. How do you call subprocess safely?
5. Why use secrets rather than random for tokens?

## Advanced
1. Design timezone-safe event processing.
2. Bound cache growth and define invalidation.
3. Prevent shell injection in subprocess calls.
4. Manage logging handlers without duplication.
5. Explain platform-dependent standard-library behavior.

## Output prediction
A monotonic clock is suitable for elapsed time because it is not intended to represent civil wall-clock time.

## Scenario
A service groups events across daylight-saving transitions. Define timestamp storage, timezone conversion and display policy.

See [worked answers](answers-and-explanations.md).