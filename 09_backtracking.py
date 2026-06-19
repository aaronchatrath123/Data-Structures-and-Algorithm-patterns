# ============================================================
# PATTERN: BACKTRACKING
# ============================================================
#
# WHAT IS IT?
# Build solutions INCREMENTALLY, and ABANDON ("backtrack") a
# partial solution as soon as you know it can't lead to a valid answer.
# It's basically brute-force with early exits (pruning).
#
# WHEN TO USE IT?
# - Generating ALL possible combinations, permutations, or subsets
# - Solving constraint puzzles (Sudoku, N-Queens)
# - Exploring all paths in a graph/grid
# - Keywords: "all possible", "generate all", "permutations",
#   "combinations", "subsets", "N-Queens", "word search"
#
# THE TEMPLATE (always the same structure):
#
#   def backtrack(start_index, current_path):
#       if base_case_met:               # valid complete solution?
#           result.append(current_path.copy())
#           return
#       for choice in available_choices:
#           if not valid(choice): continue   # prune invalid choices
#           current_path.append(choice)      # CHOOSE
#           backtrack(next_index, current_path)  # EXPLORE
#           current_path.pop()               # UNCHOOSE (backtrack)
#
# MENTAL MODEL:
# Imagine a decision tree. At each node you choose one option,
# go deeper, and if it doesn't work out, go back up and try
# a different option. Like solving a maze by trial and error,
# but you mark dead ends so you don't revisit them.
#
# ============================================================
# CLASSIC EXAMPLE 1: Generate all SUBSETS of a list
# Input: [1, 2, 3] → Output: [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]
# ============================================================

def subsets(nums: list[int]) -> list[list[int]]:
    result = []

    def backtrack(start, current):
        result.append(list(current))   # add current subset (even empty one)

        for i in range(start, len(nums)):
            current.append(nums[i])        # CHOOSE: add nums[i]
            backtrack(i + 1, current)      # EXPLORE: recurse with next elements
            current.pop()                  # UNCHOOSE: remove nums[i] (backtrack)

    backtrack(0, [])
    return result

print(subsets([1, 2, 3]))
# → [[], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]]


# ============================================================
# CLASSIC EXAMPLE 2: Generate all PERMUTATIONS
# Subsets: order doesn't matter, pick subset of elements.
# Permutations: order DOES matter, use ALL elements.
# ============================================================

def permutations(nums: list[int]) -> list[list[int]]:
    result = []

    def backtrack(current):
        if len(current) == len(nums):    # used all numbers
            result.append(list(current))
            return

        for num in nums:
            if num in current:           # PRUNE: don't reuse elements
                continue
            current.append(num)          # CHOOSE
            backtrack(current)           # EXPLORE
            current.pop()                # UNCHOOSE

    backtrack([])
    return result

print(permutations([1, 2, 3]))   # → [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]


# ============================================================
# CLASSIC EXAMPLE 3: COMBINATIONS — choose k elements from 1..n
# ============================================================

def combinations(n: int, k: int) -> list[list[int]]:
    result = []

    def backtrack(start, current):
        if len(current) == k:
            result.append(list(current))
            return

        for i in range(start, n + 1):
            # PRUNE: if remaining elements aren't enough to fill k, stop
            if (n - i + 1) < (k - len(current)):
                break

            current.append(i)
            backtrack(i + 1, current)
            current.pop()

    backtrack(1, [])
    return result

print(combinations(4, 2))   # → [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]


# ============================================================
# CLASSIC EXAMPLE 4: Combination Sum (reuse elements allowed)
# Find all combos that sum to target. Each number can be reused.
# ============================================================

def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    result = []
    candidates.sort()   # sort helps with pruning

    def backtrack(start, current, remaining):
        if remaining == 0:
            result.append(list(current))
            return

        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break   # PRUNE: sorted, so rest are also too big

            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])  # i again (reuse allowed)
            current.pop()

    backtrack(0, [], target)
    return result

print(combination_sum([2, 3, 6, 7], 7))   # → [[2,2,3],[7]]


# ============================================================
# CLASSIC EXAMPLE 5: Word Search in a grid
# Find if a word exists in a 2D grid by traversing adjacent cells
# ============================================================

def word_search(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def dfs(r, c, index):
        if index == len(word):
            return True   # matched all characters!

        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False  # out of bounds

        if board[r][c] != word[index]:
            return False  # wrong character

        # Mark as visited so we don't reuse this cell in the same path
        temp = board[r][c]
        board[r][c] = '#'   # temporarily "delete" it

        # Explore all 4 directions
        found = (dfs(r+1, c, index+1) or
                 dfs(r-1, c, index+1) or
                 dfs(r, c+1, index+1) or
                 dfs(r, c-1, index+1))

        board[r][c] = temp  # UNCHOOSE: restore the cell

        return found

    # Try starting from every cell
    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True

    return False

board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
print(word_search(board, "ABCCED"))   # True
print(word_search(board, "ABCB"))    # False (can't reuse B)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Generate all binary strings of length n (n zeros and ones).
#    Hint: at each position choose '0' or '1', recurse.
#
# 2. Generate all valid parentheses combinations for n pairs.
#    (LeetCode #22)
#    Hint: track open_count and close_count. Add '(' if open < n,
#    add ')' if close < open.
#
# MEDIUM:
# 3. Subsets II — the input has DUPLICATES; return only unique subsets.
#    (LeetCode #90)
#    Hint: sort first. Skip duplicates: if i > start and nums[i] == nums[i-1], continue.
#
# 4. Palindrome Partitioning: partition a string into substrings
#    where each part is a palindrome. (LeetCode #131)
#    Hint: try every possible first cut, check if it's a palindrome,
#    then recurse on the rest.
#
# 5. Letter Combinations of a Phone Number. (LeetCode #17)
#    Hint: map each digit to its letters. Backtrack through digits.
#
# HARDER:
# 6. N-Queens: place N queens on NxN board so none attack each other.
#    (LeetCode #51)
#    Hint: place one queen per row. Track occupied columns, diagonals,
#    anti-diagonals with sets. Prune if any conflict.
#
# 7. Sudoku Solver (LeetCode #37)
#    Hint: find an empty cell, try 1-9, validate row/col/box,
#    recurse. If stuck, backtrack.
#
