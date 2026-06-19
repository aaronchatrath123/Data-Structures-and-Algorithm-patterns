# ============================================================
# PATTERN: MONOTONIC STACK
# ============================================================
#
# WHAT IS IT?
# A stack that is always kept in SORTED ORDER (either strictly
# increasing or strictly decreasing) from bottom to top.
# When a new element violates the order, you POP until the
# order is restored, THEN push the new element.
#
# WHEN TO USE IT?
# - Finding the NEXT GREATER / NEXT SMALLER element for each position
# - Finding the PREVIOUS GREATER / PREVIOUS SMALLER element
# - Rectangle problems (largest rectangle in histogram)
# - Temperature/stock span problems
# - Keywords: "next greater", "next smaller", "previous larger",
#   "daily temperatures", "stock span", "largest rectangle"
#
# TWO FLAVORS:
# 1. DECREASING stack (top is smallest): pop when new > top
#    → finds "next greater element" for each popped element
# 2. INCREASING stack (top is largest): pop when new < top
#    → finds "next smaller element" for each popped element
#
# MENTAL MODEL:
# Imagine you're in a queue, and a very tall person walks in.
# Everyone SHORTER than them (who is behind them) will never
# be able to see the stage again. Pop those people out!
# The tall person is the "next greater" element for all of them.
#
# ============================================================
# CLASSIC EXAMPLE 1: Daily Temperatures
# For each day, how many days until a warmer temperature?
# ============================================================

def daily_temperatures(temps: list[int]) -> list[int]:
    n = len(temps)
    result = [0] * n
    stack = []   # stores INDICES (not values), in decreasing temperature order

    for i, temp in enumerate(temps):
        # Pop all days that found their "next warmer day"
        while stack and temps[stack[-1]] < temp:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx   # days waited = current_idx - prev_idx

        stack.append(i)   # push current day's index

    # Remaining elements in stack never found a warmer day → stay 0

    return result

print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
# → [1, 1, 4, 2, 1, 1, 0, 0]


# ============================================================
# CLASSIC EXAMPLE 2: Next Greater Element
# For each element, find the next element to its right that is larger.
# Return -1 if none exists.
# ============================================================

def next_greater_element(nums: list[int]) -> list[int]:
    result = [-1] * len(nums)
    stack = []   # monotonic DECREASING stack (indices)

    for i in range(len(nums)):
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]   # nums[i] is the next greater for this index
        stack.append(i)

    return result

print(next_greater_element([2, 1, 2, 4, 3]))   # → [4, 2, 4, -1, -1]


# ============================================================
# CLASSIC EXAMPLE 3: Largest Rectangle in Histogram
# For each bar, find the max rectangle it could be the shortest bar of.
# ============================================================

def largest_rectangle(heights: list[int]) -> int:
    stack = []   # monotonic INCREASING stack (indices)
    max_area = 0
    # Append 0 as a sentinel — forces all bars to be popped at the end
    heights = heights + [0]

    for i, h in enumerate(heights):
        # Pop bars that are TALLER than current (current is their right boundary)
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # Width: from the element now on top of stack to current position
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area

print(largest_rectangle([2, 1, 5, 6, 2, 3]))   # → 10  (bars of height 5 and 6)


# ============================================================
# CLASSIC EXAMPLE 4: Trapping Rain Water
# Calculate how much water is trapped between the bars.
# ============================================================

def trap(height: list[int]) -> int:
    stack = []   # monotonic DECREASING stack
    water = 0

    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()          # the valley floor
            if not stack:
                break                      # no left wall
            left = stack[-1]
            width = i - left - 1
            bounded_height = min(height[left], h) - height[bottom]
            water += width * bounded_height

        stack.append(i)

    return water

print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))   # → 6


# ============================================================
# CLASSIC EXAMPLE 5: Stock Span Problem
# For each day's price, count how many consecutive days BEFORE it
# had a price <= today's price (including today itself).
# ============================================================

def stock_span(prices: list[int]) -> list[int]:
    stack = []   # stores (price, span) pairs
    result = []

    for price in prices:
        span = 1
        while stack and stack[-1][0] <= price:
            span += stack.pop()[1]   # absorb the span of dominated days
        stack.append((price, span))
        result.append(span)

    return result

print(stock_span([100, 80, 60, 70, 60, 75, 85]))   # → [1, 1, 1, 2, 1, 4, 6]


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Next Greater Element I: for each element of nums1 (a subset of nums2),
#    find its next greater element in nums2. (LeetCode #496)
#    Hint: precompute next_greater for all of nums2 using a stack + dict.
#
# 2. Remove Duplicate Letters so result is smallest in lexicographic order.
#    (LeetCode #316)
#    Hint: monotonic increasing stack; only pop if the letter appears later.
#
# MEDIUM:
# 3. Largest Rectangle in Histogram (already shown — now understand it deeply).
#    What's the key insight about width calculation after popping?
#
# 4. 132 Pattern: find i < j < k such that nums[i] < nums[k] < nums[j].
#    (LeetCode #456)
#    Hint: iterate right to left; maintain a monotonic stack for "132 middles".
#
# 5. Online Stock Span: design a class that returns the span for each new price.
#    (LeetCode #901) — stock_span shown above, but as a class with next() method.
#
# HARDER:
# 6. Maximal Rectangle: given a binary matrix, find the largest rectangle
#    containing only 1s. (LeetCode #85)
#    Hint: reduce to "Largest Rectangle in Histogram" row by row.
#    Each row's column heights = how many consecutive 1s above this cell.
#
