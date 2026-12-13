# Standard Library — Questions and Worked Answers

## Beginner
1. **Counter:** counts hashable values and exposes most_common.
2. **deque:** efficient append/pop at both ends; useful for queues.
3. **itertools:** provides lazy iterator building blocks.
4. **logging:** supports levels, handlers, formatters and logger hierarchies.

## Intermediate
5. **monotonic vs time:** monotonic is suitable for elapsed duration; wall-clock time can jump.
6. **aware datetime:** represents an instant with timezone information; naive datetime lacks that context.
7. **defaultdict:** creates missing values through a factory; use only when automatic insertion is desired.
8. **subprocess:** prefer argument lists and check return codes; avoid shell interpolation of untrusted input.

## Advanced
9. **secrets vs random:** secrets is designed for security-sensitive randomness.
10. **zoneinfo:** uses IANA timezone data; deployment environments must supply that data.
11. **Caching:** define invalidation, size limits and concurrency expectations before adding caches.

## Worked solution
Use Counter for frequency analysis, defaultdict for grouping and itertools.islice for bounded consumption. These avoid custom loops with duplicated state while keeping semantics explicit.

## Exercises
Build a bounded queue; group records; measure a duration with monotonic; parse timezone-aware timestamps; execute a subprocess safely and test failure exit codes.