# ============================================================
# PATTERN: DYNAMIC PROGRAMMING (DP)
# ============================================================
#
# WHAT IS IT?
# Break a big problem into OVERLAPPING SUBPROBLEMS, solve each
# subproblem ONCE, and store the result so you never recompute it.
# This turns exponential brute-force into polynomial time.
#
# TWO APPROACHES:
# 1. TOP-DOWN (Memoization): recursive + cache results
#    → write the recursion naturally, add @lru_cache or a dict
# 2. BOTTOM-UP (Tabulation): fill a table iteratively from base cases
#    → usually slightly faster (no recursion overhead), often preferred
#
# WHEN TO USE DP?
# - The problem asks for COUNT, MIN, MAX, or BOOLEAN over ALL possibilities
# - It has OPTIMAL SUBSTRUCTURE: optimal solution built from optimal sub-solutions
# - It has OVERLAPPING SUBPROBLEMS: same subproblems computed repeatedly
# - Keywords: "minimum cost", "maximum profit", "number of ways",
#   "can you reach", "longest subsequence", "knapsack"
#
# HOW TO IDENTIFY THE DP STATE?
# Ask: "what information do I need to make a decision at each step?"
# That information = the state. Define dp[state] = the answer for that state.
#
# MENTAL MODEL:
# Imagine you're hiking up a mountain. Each step, you only need to know
# your current position to decide your next move — not how you got there.
# DP finds the best path by solving all sub-paths first.
#
# ============================================================
# EXAMPLE 1: Fibonacci — the hello world of DP
# ============================================================

# Brute-force recursion: O(2^n) — recomputes the same values over and over
def fib_slow(n):
    if n <= 1: return n
    return fib_slow(n-1) + fib_slow(n-2)

# Top-down (memoization): O(n)
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1: return n
    return fib_memo(n-1) + fib_memo(n-2)

# Bottom-up (tabulation): O(n) time, O(n) space
def fib_dp(n):
    if n <= 1: return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Space-optimized: O(1) space (only need last two values)
def fib_optimal(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(fib_dp(10))       # → 55
print(fib_optimal(10))  # → 55


# ============================================================
# EXAMPLE 2: Climbing Stairs — how many ways to reach step n
# (can take 1 or 2 steps at a time)
# This is just Fibonacci in disguise!
# ============================================================

def climb_stairs(n: int) -> int:
    if n <= 2: return n
    # dp[i] = number of ways to reach step i
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    return prev1

print(climb_stairs(5))   # → 8


# ============================================================
# EXAMPLE 3: 0/1 Knapsack — classic DP
# Given items with weights and values, max value within weight W
# Each item can be taken once (0 or 1 times).
# ============================================================

def knapsack(weights: list[int], values: list[int], W: int) -> int:
    n = len(weights)
    # dp[i][w] = max value using first i items with weight limit w
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            # Option 1: don't take item i
            dp[i][w] = dp[i-1][w]

            # Option 2: take item i (if it fits)
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w],
                               dp[i-1][w - weights[i-1]] + values[i-1])

    return dp[n][W]

print(knapsack([1,3,4,5], [1,4,5,7], W=7))   # → 9


# ============================================================
# EXAMPLE 4: Longest Common Subsequence (LCS)
# Subsequence = characters in order but not necessarily contiguous
# ============================================================

def lcs(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    # dp[i][j] = LCS of s1[:i] and s2[:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]    # match: extend previous LCS
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])  # no match: best of skipping one

    return dp[m][n]

print(lcs("abcde", "ace"))   # → 3  ("ace")


# ============================================================
# EXAMPLE 5: Coin Change — min coins to make amount
# Unbounded: each coin can be used unlimited times
# ============================================================

def coin_change(coins: list[int], amount: int) -> int:
    # dp[a] = min coins to make amount a
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0   # base case: 0 coins to make amount 0

    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], 1 + dp[a - coin])   # use this coin

    return dp[amount] if dp[amount] != float('inf') else -1

print(coin_change([1, 5, 10, 25], 36))   # → 3  (25+10+1)
print(coin_change([2], 3))               # → -1 (impossible)


# ============================================================
# EXAMPLE 6: Longest Increasing Subsequence (LIS)
# ============================================================

def length_of_lis(nums: list[int]) -> int:
    n = len(nums)
    # dp[i] = length of LIS ending at index i
    dp = [1] * n   # every element is an LIS of length 1 by itself

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:                   # nums[i] can extend the subsequence
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))   # → 4  ([2,3,7,101])


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. House Robber: can't rob adjacent houses, max money you can steal.
#    (LeetCode #198)
#    State: dp[i] = max money from first i houses.
#    Transition: dp[i] = max(dp[i-1], dp[i-2] + nums[i])
#
# 2. Min cost climbing stairs: each step has a cost, can skip 1 or 2.
#    (LeetCode #746)
#
# MEDIUM:
# 3. Unique Paths: robot moves only right/down on m×n grid, count paths.
#    (LeetCode #62)
#    State: dp[r][c] = paths to reach cell (r,c).
#    Transition: dp[r][c] = dp[r-1][c] + dp[r][c-1]
#
# 4. Word Break: can you segment a string using words from a dictionary?
#    (LeetCode #139)
#    State: dp[i] = can we form s[:i] using the dictionary?
#
# 5. Partition Equal Subset Sum: can you split an array into two equal-sum halves?
#    (LeetCode #416) — 0/1 knapsack variant.
#
# HARDER:
# 6. Edit Distance: minimum insertions/deletions/substitutions to turn
#    word1 into word2. (LeetCode #72) — classic 2D DP.
#
# 7. Burst Balloons: choose order to burst balloons for maximum coins.
#    (LeetCode #312) — interval DP.
#
# 8. Best Time to Buy/Sell Stock with Cooldown. (LeetCode #309)
#    States: holding stock, not holding (can buy), not holding (cooldown).
#
