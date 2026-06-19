# DSA Pattern Study Guide

Interview prep for algorithmic developer / AI engineer roles.
Each file covers one pattern: concept explanation, worked examples, and practice questions.

## Patterns

| File | Pattern | Key Use Case |
|------|---------|--------------|
| [00_big_o_complexity.py](00_big_o_complexity.py) | Big O / Complexity Analysis | How to measure and calculate time & space complexity |
| [01_two_pointers.py](01_two_pointers.py) | Two Pointers | Sorted arrays, pairs, palindromes |
| [02_sliding_window.py](02_sliding_window.py) | Sliding Window | Subarrays/substrings, longest/shortest |
| [03_binary_search.py](03_binary_search.py) | Binary Search | Sorted input, find boundary, search on answer space |
| [04_fast_slow_pointers.py](04_fast_slow_pointers.py) | Fast & Slow Pointers | Linked list cycles, find middle |
| [05_merge_intervals.py](05_merge_intervals.py) | Merge Intervals | Overlapping ranges, scheduling |
| [06_tree_bfs.py](06_tree_bfs.py) | Tree BFS | Level order, shortest path, min depth |
| [07_tree_dfs.py](07_tree_dfs.py) | Tree DFS | Path sums, validate BST, LCA |
| [08_heaps_priority_queues.py](08_heaps_priority_queues.py) | Heaps / Priority Queues | Top K, median, merge K lists |
| [09_backtracking.py](09_backtracking.py) | Backtracking | All combinations, permutations, N-Queens |
| [10_dynamic_programming.py](10_dynamic_programming.py) | Dynamic Programming | Count/min/max over all possibilities |
| [11_graphs.py](11_graphs.py) | Graph BFS/DFS | Shortest path, islands, Dijkstra |
| [12_topological_sort.py](12_topological_sort.py) | Topological Sort | Course prereqs, task dependencies |
| [13_monotonic_stack.py](13_monotonic_stack.py) | Monotonic Stack | Next greater/smaller, histogram |
| [14_prefix_sum.py](14_prefix_sum.py) | Prefix Sum | Range queries, subarray sum = K |
| [15_trie.py](15_trie.py) | Trie | Prefix search, autocomplete, word search |
| [16_union_find.py](16_union_find.py) | Union-Find | Connected components, cycle detection |
| [17_greedy.py](17_greedy.py) | Greedy | Interval scheduling, jump game, task scheduler |

## How to Study

1. **Read the pattern concept** at the top of each file (the big comment block)
2. **Read through the examples** — follow the logic with the comments
3. **Try the practice questions** at the bottom before looking anything up
4. **Re-implement from scratch** — close the file, write it from memory

## Pattern Recognition Cheat Sheet

> "sorted array + find pair" → **Two Pointers**
> "subarray/substring + longest/shortest" → **Sliding Window**
> "sorted + O(log n)" → **Binary Search**
> "linked list + cycle/middle" → **Fast & Slow Pointers**
> "overlapping intervals/meetings" → **Merge Intervals**
> "tree + level by level" → **BFS**
> "tree + paths/depth/validate" → **DFS**
> "top K / K largest / K smallest" → **Heap**
> "all combinations/permutations" → **Backtracking**
> "count/min/max ALL possibilities" → **Dynamic Programming**
> "connected components/shortest path" → **Graph BFS/DFS**
> "dependencies / must come before" → **Topological Sort**
> "next greater/smaller element" → **Monotonic Stack**
> "subarray sum equals K" → **Prefix Sum**
> "prefix / starts with / autocomplete" → **Trie**
> "dynamic connectivity / group membership" → **Union-Find**
> "locally optimal choice / scheduling" → **Greedy**
