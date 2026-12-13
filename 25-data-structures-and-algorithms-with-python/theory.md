# Data Structures and Algorithms with Python — Advanced Theory

## Complexity analysis
Use Big-O for asymptotic growth, but distinguish worst, average and amortized costs. Analyze time and auxiliary space. State input dimensions and assumptions; nested loops do not automatically imply quadratic behavior if their ranges differ.

## Core structures
Arrays/lists provide indexed access and dynamic append; insertion near the front shifts elements. Linked structures trade indexing for pointer traversal. Stacks and queues model order constraints; deque supports efficient operations at both ends. Hash tables provide average constant-time lookup under suitable hashing; heaps support priority access; trees support ordered operations when balanced.

## Algorithmic patterns
Use two pointers for ordered/sequential scans, sliding windows for contiguous ranges, prefix sums for repeated range aggregation, binary search for monotonic predicates, BFS for unweighted shortest paths, DFS for traversal/backtracking, and dynamic programming when overlapping subproblems and optimal substructure exist.

## Python-specific choices
Use collections.deque for queues, heapq for heaps, bisect for sorted sequences, Counter/defaultdict for counting/grouping, and set/dict for membership. Avoid list.pop(0) for queue workloads.

## Correctness
Define invariants, preconditions and postconditions. Test empty/singleton inputs, duplicates, negative values, sorted/reverse-sorted data and boundary sizes. Prefer clear implementations before micro-optimizing.