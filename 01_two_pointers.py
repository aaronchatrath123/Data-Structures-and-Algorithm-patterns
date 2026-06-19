# ============================================================
# PATTERN: TWO POINTERS
# ============================================================
#
# WHAT IS IT?
# You use TWO index variables (pointers) that move through a
# list (or string) — usually from opposite ends toward the
# middle, or both moving forward at different speeds.
#
# WHEN TO USE IT?
# - The input is a SORTED array or string
# - You need to find a PAIR (or triplet) that satisfies some condition
# - You're comparing elements from both ends of a sequence
# - Keywords: "pair", "two numbers that sum to", "palindrome", "reverse"
#
# WHY IS IT GOOD?
# Brute-force would be O(n²) — check every pair.
# Two pointers gets you O(n) — each pointer moves at most n steps total.
#
# MENTAL MODEL:
# Imagine two people walking toward each other on a street.
# They each take one step at a time based on a condition.
# They stop when they meet in the middle.
#
# ============================================================
# CLASSIC EXAMPLE: "Two Sum II" — find two numbers that add to target
# Input is SORTED, return the 1-indexed positions.
# ============================================================

def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left = 0                  # start pointer at the beginning
    right = len(numbers) - 1  # start pointer at the end

    while left < right:       # keep going until the pointers meet
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [left + 1, right + 1]   # found it! (1-indexed)
        elif current_sum < target:
            left += 1   # sum too small → move left pointer RIGHT to get bigger number
        else:
            right -= 1  # sum too big  → move right pointer LEFT to get smaller number

    return []  # no solution found


# Quick test
print(two_sum_sorted([2, 7, 11, 15], 9))   # → [1, 2]
print(two_sum_sorted([1, 3, 4, 5, 7], 9))  # → [3, 5] (4+5 or 3-indexed? 4,5 → [3,4])


# ============================================================
# VARIANT: Check if a string is a palindrome
# (same idea — compare from both ends)
# ============================================================

def is_palindrome(s: str) -> bool:
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False    # mismatch → not a palindrome
        left += 1
        right -= 1

    return True  # made it through → palindrome

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given a sorted array, remove duplicates IN-PLACE and return
#    the new length. (LeetCode #26)
#    Hint: one pointer tracks the "last unique" position, the
#    other scans forward

def removeDuplicates(nums: list[int]) -> int:
    slow = 0
    
    for fast in range(1, len(nums)):
        if(nums[fast] != nums[slow]):
            slow+=1
            nums[slow] = nums[fast]

    return slow + 1

#
# 2. Given an array, move all zeros to the end while keeping
#    the order of non-zero elements. (LeetCode #283)
#    Hint: one pointer marks where the next non-zero should go.
#
def removeAllZeros(nums: list[int]):
    slow = 0

    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow] = nums[fast]
            slow += 1
# MEDIUM:
# 3. Given a sorted array, find all TRIPLETS that sum to zero.
#    (LeetCode #15 — 3Sum)
#    Hint: fix one number with a loop, then use two-pointer on
#    the rest of the array.
#
# 4. Given a string with non-alphanumeric characters, check if
#    it's a valid palindrome (ignore non-letters and case).
#    (LeetCode #125)
#    Hint: skip non-alnum chars while moving your pointers.
#
# HARDER:
# 5. Given an array of heights (like a bar chart), find the
#    container that holds the most water. (LeetCode #11)
#    Hint: area = min(heights[left], heights[right]) * (right-left).
#    Move the pointer on whichever side is shorter.
#
