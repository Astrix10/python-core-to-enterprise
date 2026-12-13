# Data Structures and Algorithms — Questions and Worked Answers

## Beginner
1. **Stack:** LIFO; append/pop at the end of a list.
2. **Queue:** FIFO; use deque rather than list.pop(0).
3. **Big-O:** describes asymptotic growth, not exact runtime.
4. **Binary search:** requires a monotonic/sorted search space and runs O(log n).

## Intermediate
5. **BFS vs DFS:** BFS explores by layers and finds shortest paths in unweighted graphs; DFS explores depth-first.
6. **Sliding window:** maintains state over a contiguous range to avoid recomputing every subarray.
7. **Prefix sum:** supports range-sum queries after linear preprocessing.
8. **Heap:** supports efficient access to the minimum (heapq is a min-heap).

## Advanced
9. **Dynamic programming:** applies when subproblems overlap and optimal substructure holds.
10. **Amortized analysis:** averages cost over a sequence of operations, such as dynamic-array append.
11. **Hash collision:** multiple keys share hash buckets; equality resolves candidate matches.
12. **Invariant:** a property maintained across algorithm steps and used to prove correctness.

## Output-based
BFS on A→B,C; B→D; C→D from A yields distances A:0, B:1, C:1, D:2.

## Worked solution
Use deque, mark a node visited when enqueued, and assign distance once. This prevents duplicate queue entries and yields O(V+E) traversal for adjacency-list graphs.

## Exercises
Implement stack/queue; binary search boundaries; sliding-window maximum; BFS/DFS; top-k with heapq; dynamic programming for a classic recurrence. Include correctness argument and complexity.