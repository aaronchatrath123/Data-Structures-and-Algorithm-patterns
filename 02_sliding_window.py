# ============================================================
# PATTERN: SLIDING WINDOW
# ============================================================
#
# WHAT IS IT?
# A "window" is a contiguous chunk of a list or string.
# You slide it from left to right, adding an element on the
# right and (sometimes) removing one from the left.
#
# WHEN TO USE IT?
# - You need to find a SUBARRAY or SUBSTRING that satisfies
#   some condition (max sum, min length, contains all chars…)
# - Keywords: "subarray", "substring", "contiguous", "window",
#   "longest", "shortest", "at most K", "exactly K"
#
# TWO FLAVORS:
# 1. FIXED SIZE window — window size k never changes.
#    → just march it forward, add right element, remove left element
#
# 2. DYNAMIC SIZE window — window grows/shrinks based on a condition.
#    → grow: right pointer moves right
#    → shrink: left pointer moves right (until condition is satisfied again)
#
# MENTAL MODEL:
# Imagine a magnifying glass sliding across a newspaper headline.
# Fixed: glass is always the same size.
# Dynamic: glass grows until it finds what you want, then shrinks.
#
# ============================================================
# CLASSIC EXAMPLE 1 (FIXED): Max sum of subarray of size k
# ============================================================

def max_sum_subarray(arr: list[int], k: int) -> int:
    # Build the first window of size k
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide the window: add the new right element, remove the old left element
    for i in range(k, len(arr)):
        window_sum += arr[i]       # bring in the new right element
        window_sum -= arr[i - k]   # kick out the element that fell off the left
        max_sum = max(max_sum, window_sum)

    return max_sum

print(max_sum_subarray([2, 1, 5, 1, 3, 2], k=3))  # → 9  (5+1+3)


# ============================================================
# CLASSIC EXAMPLE 2 (DYNAMIC): Longest substring without repeating chars
# ============================================================

def longest_no_repeat(s: str) -> int:
    char_set = set()   # tracks what's currently inside the window
    left = 0
    max_len = 0

    for right in range(len(s)):
        # SHRINK: if the new char is already in window, kick out from the left
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # GROW: add the new character to the window
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len

print(longest_no_repeat("abcabcbb"))  # → 3  ("abc")
print(longest_no_repeat("pwwkew"))    # → 3  ("wke")


# ============================================================
# CLASSIC EXAMPLE 3 (DYNAMIC): Minimum window substring
# Find the smallest substring of s that contains all chars of t
# ============================================================
from collections import Counter

def min_window(s: str, t: str) -> str:
    need = Counter(t)       # how many of each char we still need
    missing = len(t)        # total chars we still need to satisfy
    left = 0
    best_start, best_len = 0, float('inf')

    for right, char in enumerate(s):
        # If this char is needed, reduce the missing count
        if need[char] > 0:
            missing -= 1
        need[char] -= 1    # always decrement (tracks excess too)

        # When all chars are covered, try to shrink from the left
        if missing == 0:
            # Shrink: skip chars that are in excess (or not in t)
            while need[s[left]] < 0:
                need[s[left]] += 1
                left += 1

            # Record best window
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_start = left

            # Now move left past the current "anchor" to search for a new window
            need[s[left]] += 1
            missing += 1
            left += 1

    return s[best_start:best_start + best_len] if best_len < float('inf') else ""

print(min_window("ADOBECODEBANC", "ABC"))  # → "BANC"


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Find the average of all contiguous subarrays of size k.
#    (just the fixed-window template, slightly modified)
#
# 2. Given a binary array, find the max number of consecutive 1s
#    if you can flip AT MOST one 0. (LeetCode #1004 variant)
#
# MEDIUM:
# 3. Find the length of the longest substring with AT MOST k
#    distinct characters. (LeetCode #340)
#    Hint: use a dict to count chars in window; shrink when dict > k.
#
# 4. Given an array of positive ints and a target sum, find the
#    minimum length subarray whose sum >= target. (LeetCode #209)
#    Hint: dynamic window — grow until sum >= target, then shrink.
#
# 5. Permutation in String: given s1 and s2, return True if any
#    permutation of s1 is a substring of s2. (LeetCode #567)
#    Hint: fixed window of size len(s1), compare char counts.
#
# HARDER:
# 6. Sliding window maximum: given an array and window size k,
#    return the max of each window. (LeetCode #239)
#    Hint: use a deque (monotonic queue) to track candidates.
#
