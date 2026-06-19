# ============================================================
# PATTERN: PREFIX SUM (Cumulative Sum)
# ============================================================
#
# WHAT IS IT?
# Precompute an array where prefix[i] = sum of all elements
# from index 0 to i-1. Then any subarray sum [l, r] can be
# computed in O(1): prefix[r+1] - prefix[l].
#
# WHEN TO USE IT?
# - You have MANY range sum queries on a STATIC array
# - You need to count subarrays with a specific sum
# - You need to find the longest subarray with a given sum
# - Keywords: "subarray sum", "range sum", "count subarrays",
#   "sum equals k", "prefix", "cumulative"
#
# WHY IS IT FAST?
# Without prefix sums: each query is O(n) → q queries = O(n*q)
# With prefix sums: O(n) to build, O(1) per query
#
# THE KEY FORMULA:
#   sum(l, r) = prefix[r+1] - prefix[l]
#
# MENTAL MODEL:
# Imagine a water pipe with valves at each segment.
# prefix[i] = total flow from start to position i.
# Flow in segment [l, r] = flow to r+1 MINUS flow to l.
#
# ============================================================
# CLASSIC EXAMPLE 1: Range Sum Query
# ============================================================

class NumArray:
    def __init__(self, nums: list[int]):
        # Build prefix sums: prefix[i] = sum(nums[0..i-1])
        self.prefix = [0] * (len(nums) + 1)
        for i, num in enumerate(nums):
            self.prefix[i+1] = self.prefix[i] + num

    def sum_range(self, left: int, right: int) -> int:
        # Sum from index left to right (inclusive)
        return self.prefix[right + 1] - self.prefix[left]

arr = NumArray([1, 2, 3, 4, 5])
print(arr.sum_range(1, 3))   # → 9  (2+3+4)
print(arr.sum_range(0, 4))   # → 15 (all)


# ============================================================
# CLASSIC EXAMPLE 2: Subarray Sum Equals K
# Count the number of subarrays that sum to exactly k.
# Key trick: use a HASHMAP to store prefix sums seen so far.
# If prefix[j] - prefix[i] == k, then subarray [i, j-1] sums to k.
# So we need: prefix[j] - k == some previous prefix sum.
# ============================================================

from collections import defaultdict

def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    count = 0
    prefix_sum = 0
    # seen[s] = how many times we've seen prefix sum s
    seen = defaultdict(int)
    seen[0] = 1   # empty prefix (sum = 0) exists once

    for num in nums:
        prefix_sum += num
        # If prefix_sum - k was seen before, those form valid subarrays
        count += seen[prefix_sum - k]
        seen[prefix_sum] += 1

    return count

print(subarray_sum_equals_k([1, 1, 1], k=2))       # → 2  ([0,1] and [1,2])
print(subarray_sum_equals_k([1, 2, 3], k=3))       # → 2  ([0,1] and [2])
print(subarray_sum_equals_k([1, -1, 1], k=1))      # → 3


# ============================================================
# CLASSIC EXAMPLE 3: Longest Subarray with Sum = K
# Same trick: find first occurrence of each prefix sum.
# ============================================================

def longest_subarray_sum_k(nums: list[int], k: int) -> int:
    prefix_sum = 0
    first_seen = {0: -1}  # prefix sum 0 first seen at index -1 (before array)
    max_len = 0

    for i, num in enumerate(nums):
        prefix_sum += num
        if prefix_sum - k in first_seen:
            length = i - first_seen[prefix_sum - k]
            max_len = max(max_len, length)
        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = i  # only store FIRST occurrence (for longest)

    return max_len

print(longest_subarray_sum_k([1, -1, 5, -2, 3], k=3))   # → 4  ([1,-1,5,-2])


# ============================================================
# CLASSIC EXAMPLE 4: 2D Prefix Sum (Matrix)
# Extend the idea to 2D: find sum of any rectangular submatrix in O(1)
# ============================================================

class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        rows, cols = len(matrix), len(matrix[0])
        # prefix[r][c] = sum of all elements in rectangle from (0,0) to (r-1,c-1)
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(rows):
            for c in range(cols):
                self.prefix[r+1][c+1] = (matrix[r][c]
                                         + self.prefix[r][c+1]    # above
                                         + self.prefix[r+1][c]    # left
                                         - self.prefix[r][c])     # subtract double-counted corner

    def sum_region(self, r1, c1, r2, c2) -> int:
        return (self.prefix[r2+1][c2+1]
                - self.prefix[r1][c2+1]    # remove rows above
                - self.prefix[r2+1][c1]    # remove cols to the left
                + self.prefix[r1][c1])     # add back double-subtracted corner

matrix = [[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]
nm = NumMatrix(matrix)
print(nm.sum_region(2, 1, 4, 3))   # → 8


# ============================================================
# CLASSIC EXAMPLE 5: Contiguous Array
# Find longest subarray with equal number of 0s and 1s.
# Trick: replace 0 with -1. Now we need longest subarray with sum = 0.
# ============================================================

def find_max_length(nums: list[int]) -> int:
    # Transform: 0 → -1, so equal 0s and 1s means sum = 0
    prefix_sum = 0
    first_seen = {0: -1}
    max_len = 0

    for i, num in enumerate(nums):
        prefix_sum += 1 if num == 1 else -1

        if prefix_sum in first_seen:
            max_len = max(max_len, i - first_seen[prefix_sum])
        else:
            first_seen[prefix_sum] = i

    return max_len

print(find_max_length([0,1,0,1,0,0,1]))   # → 6  (indices 1-6)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given an array, build the prefix sum array and answer
#    Q range sum queries in O(1) each.
#
# 2. Find the "pivot index" where sum of left equals sum of right.
#    (LeetCode #724)
#    Hint: total_sum - prefix_so_far - nums[i] == prefix_so_far
#
# MEDIUM:
# 3. Count number of subarrays with sum divisible by k. (LeetCode #974)
#    Hint: same prefix sum + hashmap trick. Key insight: if
#    prefix[j] % k == prefix[i] % k, then subarray [i+1..j] is divisible by k.
#
# 4. Maximum Size Subarray Sum Equals k. (LeetCode #325)
#    Same as longest_subarray_sum_k above — practice it.
#
# 5. Product of Array Except Self (LeetCode #238)
#    Hint: prefix PRODUCT (not sum). Also a postfix product from the right.
#    result[i] = prefix_product[i] * postfix_product[i]
#
# HARDER:
# 6. Count Subarrays with Score Less Than K (LeetCode #2302)
#    Score = sum * length. Sliding window + prefix sums.
#
# 7. Maximum Sum of Two Non-Overlapping Subarrays (LeetCode #1031)
#    Hint: prefix sums + track max subarray of length L seen so far.
#
