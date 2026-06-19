# ============================================================
# PATTERN: BINARY SEARCH
# ============================================================
#
# WHAT IS IT?
# Instead of scanning every element (O(n)), you repeatedly
# cut the search space IN HALF by checking the middle.
# Each check eliminates half the remaining candidates → O(log n).
#
# WHEN TO USE IT?
# - The input is SORTED (numbers, characters, booleans, etc.)
# - You're looking for a specific value OR the boundary where
#   some condition flips from False to True (or True to False)
# - Keywords: "sorted array", "find position", "first/last occurrence",
#   "minimum/maximum that satisfies", "rotated array"
#
# THE THREE KEY VARIANTS:
# 1. Classic: find exact target
# 2. Left boundary: find first position where condition is True
# 3. Right boundary: find last position where condition is True
#
# MENTAL MODEL:
# Think of a phone book. To find "Smith" you don't start at page 1 —
# you open to the middle, see if Smith is before or after, then
# flip to the middle of the remaining half. Repeat until found.
#
# THE TRICKY PART: off-by-one errors.
# The safest template: use left <= right and return -1 if not found.
#
# ============================================================
# VARIANT 1: Classic binary search — find exact target
# ============================================================

def binary_search(arr: list[int], target: int) -> int:
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2  # avoids integer overflow (good habit)

        if arr[mid] == target:
            return mid          # found it!
        elif arr[mid] < target:
            left = mid + 1      # target is in the RIGHT half → move left up
        else:
            right = mid - 1     # target is in the LEFT half → move right down

    return -1  # not found

print(binary_search([1, 3, 5, 7, 9, 11], 7))   # → 3
print(binary_search([1, 3, 5, 7, 9, 11], 6))   # → -1


# ============================================================
# VARIANT 2: Find the LEFTMOST (first) occurrence of target
# ============================================================

def search_first(arr: list[int], target: int) -> int:
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            result = mid       # record this position, but keep searching LEFT
            right = mid - 1   # ← force search to go left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result

print(search_first([1, 3, 3, 3, 7], 3))   # → 1 (first 3)


# ============================================================
# VARIANT 3: Binary search on the ANSWER (not an array!)
# "Find the minimum capacity such that you can ship all packages in D days"
# The answer space is sorted: if capacity X works, capacity X+1 also works.
# So we binary search on possible capacities.
# ============================================================

def can_ship(weights, capacity, days):
    # Check if we can ship all packages within 'days' using given capacity
    current_load = 0
    days_needed = 1
    for w in weights:
        if current_load + w > capacity:
            days_needed += 1   # start a new day
            current_load = 0
        current_load += w
    return days_needed <= days

def ship_within_days(weights: list[int], days: int) -> int:
    # Minimum possible capacity: heaviest single package (can't split packages)
    # Maximum possible capacity: ship everything in one day
    left = max(weights)
    right = sum(weights)

    while left < right:
        mid = left + (right - left) // 2
        if can_ship(weights, mid, days):
            right = mid     # mid works, try smaller
        else:
            left = mid + 1  # mid doesn't work, need bigger

    return left  # left == right at the end → minimum valid capacity

print(ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days=5))  # → 15


# ============================================================
# VARIANT 4: Search in a ROTATED sorted array
# [4, 5, 6, 7, 0, 1, 2] — one half is always sorted
# ============================================================

def search_rotated(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid

        # Figure out which half is the "sorted" half
        if nums[left] <= nums[mid]:          # LEFT half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1             # target is in the sorted left half
            else:
                left = mid + 1              # target must be in the right half
        else:                                # RIGHT half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1              # target is in the sorted right half
            else:
                right = mid - 1             # target must be in the left half

    return -1

print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0))  # → 4
print(search_rotated([4, 5, 6, 7, 0, 1, 2], 3))  # → -1


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Find the index of the first "bad version" in a sequence
#    1..n where isBadVersion(v) returns True for bad versions.
#    (LeetCode #278) — classic "left boundary" binary search.
#
# 2. Given a sorted array that may have duplicates, return the
#    range [first, last] of a target. (LeetCode #34)
#    Hint: run search_first AND search_last variants.
#
# MEDIUM:
# 3. Find the minimum element in a rotated sorted array.
#    (LeetCode #153)
#    Hint: the minimum is always in the "unsorted" half.
#
# 4. Given a 2D matrix sorted row-by-row and where each row's
#    first element > previous row's last, search for a target.
#    (LeetCode #74)
#    Hint: treat the matrix as a flat sorted array of size m*n.
#
# 5. Koko the monkey eats bananas. Given piles and H hours,
#    find the minimum eating speed k. (LeetCode #875)
#    Hint: binary search on the answer (k), just like ship_within_days.
#
# HARDER:
# 6. Find the median of two sorted arrays in O(log(m+n)).
#    (LeetCode #4) — binary search on partition positions.
#
