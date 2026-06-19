# ============================================================
# BIG O NOTATION — How to measure algorithm efficiency
# ============================================================
#
# WHAT IS BIG O?
# Big O describes how the RUNTIME or MEMORY USAGE of an algorithm
# GROWS as the input size (n) grows. It's not about exact seconds —
# it's about the SHAPE of the growth curve.
#
# WHY DOES IT MATTER?
# A bad algorithm on n=100 might be fine.
# The same bad algorithm on n=1,000,000 might take days.
# Big O lets you predict this BEFORE running the code.
#
# THE RULES OF BIG O:
# 1. DROP CONSTANTS     → O(2n) is just O(n)
# 2. DROP LOWER TERMS   → O(n² + n) is just O(n²)
# 3. WORST CASE         → we usually care about the worst scenario
# 4. DIFFERENT INPUTS   → two separate inputs get different variables
#                         O(a + b), not O(n + n) = O(2n)
#
# ============================================================
# THE COMPLEXITY LADDER (from best to worst)
# ============================================================
#
#  O(1)        Constant    — doesn't matter how big input is, same speed
#  O(log n)    Logarithmic — doubles input → only 1 more step (binary search)
#  O(n)        Linear      — doubles input → doubles work (one loop)
#  O(n log n)  Linearithmic— typical for good sorting algorithms
#  O(n²)       Quadratic   — doubles input → 4x work (nested loops)
#  O(2^n)      Exponential — adds 1 to input → doubles work (brute-force subsets)
#  O(n!)       Factorial   — adds 1 to input → n times more work (all permutations)
#
# Visualized:
#   n=10:    O(1)=1,  O(log n)=3,  O(n)=10,  O(n²)=100,   O(2^n)=1024
#   n=100:   O(1)=1,  O(log n)=7,  O(n)=100, O(n²)=10000, O(2^n)=way too big
#


# ============================================================
# SECTION 1: TIME COMPLEXITY
# ============================================================

# ------ O(1) — CONSTANT ------
# No loops, no recursion, direct access. Always same speed.

def get_first(arr):
    return arr[0]          # index access is O(1) — doesn't matter if arr has 10 or 10M items

def add(a, b):
    return a + b           # arithmetic is O(1)

# dict/set lookup is O(1) average (hash table under the hood)
def in_set(s, val):
    return val in s        # O(1) — not O(n) like a list search!


# ------ O(log n) — LOGARITHMIC ------
# Each step CUTS the problem in half. You rarely write O(log n) by hand;
# it comes from: binary search, balanced BST operations, heap push/pop.
# KEY TELL: you see `mid = (left + right) // 2` or `n //= 2` in a loop.

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:   return mid
        elif arr[mid] < target:  left = mid + 1   # cut RIGHT half → half the work remains
        else:                    right = mid - 1  # cut LEFT half  → half the work remains
    return -1
# n=1000: at most 10 steps (log₂ 1000 ≈ 10). Beautiful.


# ------ O(n) — LINEAR ------
# One pass through the input. One loop, no nesting.
# KEY TELL: a single `for item in arr` or `while` that touches each element once.

def find_max(arr):
    max_val = arr[0]
    for num in arr:          # one loop → O(n)
        max_val = max(max_val, num)
    return max_val

def two_sum(arr, target):
    seen = {}
    for i, num in enumerate(arr):    # one loop → O(n)
        complement = target - num
        if complement in seen:        # dict lookup is O(1)
            return [seen[complement], i]
        seen[num] = i
    return []
# Even though there's a dict lookup inside the loop, it's O(1) → total is still O(n)


# ------ O(n log n) — LINEARITHMIC ------
# What you get when you do a O(log n) operation for each of n elements.
# The most common case: SORTING.
# Python's sort() and sorted() are O(n log n). Most interview solutions
# that start with "sort the array first" have at least O(n log n) time.

def sort_and_find(arr, target):
    arr.sort()                   # O(n log n)
    return binary_search(arr, target)   # O(log n) — dominated by sort
# Total: O(n log n) + O(log n) = O(n log n)  (drop lower term)


# ------ O(n²) — QUADRATIC ------
# Nested loops where both iterate over the input.
# KEY TELL: `for i in range(n): for j in range(n):`
# This is the "brute force" complexity you want to AVOID.

def has_duplicate_brute(arr):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):  # nested loop → O(n²)
            if arr[i] == arr[j]:
                return True
    return False
# Compare: using a set makes this O(n). Always ask: can I replace inner loop with a dict/set?

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):           # O(n)
        for j in range(n - i - 1):  # O(n)
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
# Two nested loops over n → O(n²)


# ------ O(2^n) — EXPONENTIAL ------
# Each new element DOUBLES the work. Common in brute-force recursion
# and generating ALL subsets.
# KEY TELL: recursion that branches into 2 recursive calls.

def fib_brute(n):
    if n <= 1: return n
    return fib_brute(n - 1) + fib_brute(n - 2)  # TWO branches each call → O(2^n)
# fib(50) with this = ~1 quadrillion operations. Use DP (O(n)) instead.


# ------ O(n!) — FACTORIAL ------
# Generating ALL permutations. Grows unimaginably fast.
# n=10 → 3.6 million permutations. n=20 → 2.4 quintillion.

import itertools
def all_permutations(arr):
    return list(itertools.permutations(arr))  # O(n!) to generate them all


# ============================================================
# SECTION 2: HOW TO CALCULATE TIME COMPLEXITY STEP BY STEP
# ============================================================
#
# RULE 1: Each simple statement = O(1)
# RULE 2: A loop of n iterations = O(n) × (cost of body)
# RULE 3: Nested loops MULTIPLY:  O(n) × O(n) = O(n²)
# RULE 4: Sequential code ADDS:   O(n) + O(n²) = O(n²)  (keep dominant)
# RULE 5: Recursion = draw the call tree, count total nodes
#
# Let's work through some examples:

def example_analysis(arr):
    result = []                         # O(1)

    for i in range(len(arr)):           # O(n) iterations
        result.append(arr[i] * 2)      # O(1) body
                                        # → this block: O(n)

    for i in range(len(arr)):           # O(n) iterations
        for j in range(len(arr)):       # O(n) iterations
            if arr[i] + arr[j] == 10:  # O(1) body
                print(arr[i], arr[j])  # O(1)
                                        # → this block: O(n²)

    return result
# Total: O(n) + O(n²) = O(n²)  (drop lower term O(n))


# TRICKY CASE: What if the inner loop doesn't go to n?
def tricky_nested(arr):
    for i in range(len(arr)):            # O(n)
        for j in range(i, len(arr)):     # varies: n, n-1, n-2, ..., 1
            print(arr[i], arr[j])
# Inner loop total iterations: n + (n-1) + (n-2) + ... + 1 = n(n+1)/2
# That's still O(n²) — the triangle still grows quadratically.


# TRICKY CASE: log n inside a loop
def log_inside_loop(n):
    i = 1
    while i < n:         # O(n) iterations
        j = 1
        while j < n:     # O(log n) iterations (j doubles each time)
            j *= 2
        i += 1
# Total: O(n) × O(log n) = O(n log n)


# TRICKY CASE: Two separate inputs
def two_inputs(arr_a, arr_b):
    for a in arr_a:          # O(a) — length of arr_a
        for b in arr_b:      # O(b) — length of arr_b
            print(a, b)
# Total: O(a × b), NOT O(n²)
# If arr_a is huge and arr_b is tiny, this is basically O(n).
# Always use different variables for different inputs.


# ============================================================
# SECTION 3: SPACE COMPLEXITY
# ============================================================
#
# Space complexity = extra memory your algorithm uses
# (not counting the input itself — that's already "given")
#
# COUNT: variables, data structures you CREATE, recursion call stack depth
#
# O(1) space — only a few variables, no extra data structures
# O(n) space — create an array/dict proportional to input size
# O(log n) space — recursion depth of binary search (call stack)
# O(n) space — recursion depth of DFS on a tree of height n

def space_o1(arr):
    total = 0           # just one variable → O(1) space
    for num in arr:
        total += num
    return total

def space_on(arr):
    doubled = [x * 2 for x in arr]   # new list of size n → O(n) space
    return doubled

def space_recursion(n):
    if n <= 0: return 0
    return n + space_recursion(n - 1)
# Call stack goes n levels deep → O(n) space
# (even though we don't create any data structures)

def binary_search_recursive(arr, target, left, right):
    if left > right: return -1
    mid = (left + right) // 2
    if arr[mid] == target: return mid
    elif arr[mid] < target: return binary_search_recursive(arr, target, mid+1, right)
    else: return binary_search_recursive(arr, target, left, mid-1)
# Recursion depth = log n → O(log n) space


# ============================================================
# SECTION 4: COMMON DATA STRUCTURE OPERATION COSTS
# ============================================================
#
# Memorize these — they come up constantly.
#
# LIST (Python):
#   Access by index:   O(1)
#   Append to end:     O(1) amortized
#   Insert at index:   O(n)  ← shifts everything right
#   Delete at index:   O(n)  ← shifts everything left
#   Search (x in list): O(n)
#   Sort:              O(n log n)
#
# DICT / SET (Python):
#   Insert:            O(1) average
#   Delete:            O(1) average
#   Lookup (x in d):   O(1) average    ← huge advantage over list!
#   Worst case: O(n) — hash collisions, but ignore in interviews
#
# DEQUE (collections.deque):
#   Append left/right: O(1)
#   Pop left/right:    O(1)
#   (List pop from front is O(n) — use deque for queues!)
#
# HEAP (heapq):
#   heappush:          O(log n)
#   heappop:           O(log n)
#   heap[0] (peek):    O(1)
#   heapify:           O(n)
#
# SORTED LIST / BST:
#   Insert/delete/search: O(log n)


# ============================================================
# SECTION 5: REAL PATTERN → COMPLEXITY MAPPING
# ============================================================
#
#  Two Pointers:         O(n) time, O(1) space
#  Sliding Window:       O(n) time, O(1) or O(k) space
#  Binary Search:        O(log n) time, O(1) space
#  BFS/DFS on graph:     O(V + E) time, O(V) space  (V=vertices, E=edges)
#  BFS/DFS on tree:      O(n) time, O(n) space (call stack or queue)
#  Sorting first:        O(n log n) time, O(1) or O(n) space
#  Heap of size k:       O(n log k) time, O(k) space
#  DP with 1D table:     O(n) space
#  DP with 2D table:     O(m × n) space
#  Backtracking subsets: O(2^n) time, O(n) space (recursion depth)
#  Backtracking perms:   O(n!) time, O(n) space


# ============================================================
# SECTION 6: WORKED COMPLEXITY ANALYSIS EXAMPLES
# ============================================================

# EXAMPLE A: What is the complexity of this?
def example_a(n):
    count = 0
    i = n
    while i > 0:
        count += 1
        i //= 2          # i is halved each time: n, n/2, n/4, ..., 1
    return count
# Answer: O(log n) — the number of times you can halve n before reaching 0 is log₂(n)


# EXAMPLE B: What about this?
def example_b(arr):
    result = set()
    for i in range(len(arr)):       # O(n)
        for j in range(i, len(arr)):  # O(n) total across all i
            result.add(arr[i] + arr[j])  # O(1) set add
    return result
# Answer: O(n²) time (nested loop), O(n²) space worst case (set can hold n² unique sums)


# EXAMPLE C: Recursive Fibonacci with memoization
from functools import lru_cache
@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1: return n
    return fib_memo(n-1) + fib_memo(n-2)
# Answer: O(n) time — each value computed exactly once, cached after that
#         O(n) space — cache stores n values + call stack depth n


# EXAMPLE D: Merge Sort
def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])    # T(n/2)
    right = merge_sort(arr[mid:])    # T(n/2)
    return merge(left, right)        # O(n) to merge

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
# Recurrence: T(n) = 2T(n/2) + O(n) → by Master Theorem = O(n log n)
# Space: O(n) for the merge step + O(log n) call stack = O(n)


# ============================================================
# PRACTICE QUESTIONS — figure out the complexity of each
# ============================================================
#
# For each snippet below, determine TIME and SPACE complexity.
# Answers are at the bottom of the file.
#
# QUESTION 1:
def q1(n):
    total = 0
    for i in range(n):
        for j in range(10):    # note: j goes to 10, not n
            total += i * j
    return total
# Time: ?    Space: ?
#
#
# QUESTION 2:
def q2(arr):
    if len(arr) == 0: return []
    mid = len(arr) // 2
    left  = q2(arr[:mid])
    right = q2(arr[mid+1:])
    return left + [arr[mid]] + right
# Time: ?    Space: ?
#
#
# QUESTION 3:
def q3(s):
    seen = {}
    for char in s:
        seen[char] = seen.get(char, 0) + 1
    return seen
# Time: ?    Space: ?
#
#
# QUESTION 4:
def q4(n):
    if n <= 0: return 0
    return q4(n // 3) + q4(n // 3)
# Time: ?    Space: ?
# (Hint: draw the call tree — how many levels? how many nodes per level?)
#
#
# QUESTION 5:
def q5(arr):
    result = []
    for i in range(len(arr)):         # O(?)
        for j in range(i, len(arr)):  # O(?)
            sub = arr[i:j+1]          # O(?) — slicing creates a copy!
            result.append(sub)
    return result
# Time: ?    Space: ?
# (Careful — the slice arr[i:j+1] is O(j-i) not O(1))
#
#
# QUESTION 6: Given this BFS:
from collections import deque
def q6(graph, start):         # graph has V vertices and E edges
    visited = set()
    queue = deque([start])
    visited.add(start)
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
# Time: ?    Space: ?
#
#
# ============================================================
# ANSWERS
# ============================================================
#
# Q1: Time O(n) — outer loop is O(n), inner is O(10) = O(1) constant → O(n×1) = O(n)
#     Space O(1) — just `total` variable
#
# Q2: Time O(n log n) — this is basically merge sort without the merge step.
#     Recursion splits in half (log n levels), each level processes n total elements.
#     Space O(n log n) — arr[:mid] creates copies at each level
#
# Q3: Time O(n) — one loop over the string
#     Space O(k) — where k = number of unique characters (at most 26 for lowercase)
#                  Often written O(1) since k is bounded by the alphabet size
#
# Q4: Time O(n^0.63) — each call makes 2 calls on n/3.
#     T(n) = 2T(n/3) + O(1) → by Master Theorem: O(n^log_3(2)) ≈ O(n^0.63)
#     This is BETTER than O(n)! (Most interviewers won't ask this deep.)
#     Space O(log₃ n) — recursion depth (how many times you can divide by 3)
#
# Q5: Time O(n³) — outer O(n), inner O(n), slice is O(n) → n × n × n
#     Space O(n³) — storing all subarrays, total characters = O(n³)
#
# Q6: Time O(V + E) — visit each vertex once (V), process each edge once (E)
#     Space O(V) — visited set + queue hold at most V nodes
#
