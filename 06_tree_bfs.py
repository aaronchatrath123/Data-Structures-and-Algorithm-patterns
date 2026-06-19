# ============================================================
# PATTERN: TREE BFS (Breadth-First Search / Level Order Traversal)
# ============================================================
#
# WHAT IS IT?
# Visit every node in a tree LEVEL BY LEVEL — all nodes at depth 1,
# then depth 2, then depth 3, etc. Uses a QUEUE (FIFO).
#
# WHEN TO USE IT?
# - You need to process nodes LEVEL BY LEVEL
# - Finding the SHORTEST PATH in an unweighted graph/tree
# - Finding nodes at a specific depth
# - Keywords: "level order", "minimum depth", "right side view",
#   "zigzag", "cousins", "shortest path"
#
# WHY A QUEUE?
# Queue is FIFO — first in, first out.
# You add children to the back and process from the front.
# This naturally gives you level-by-level ordering.
#
# THE TEMPLATE (memorize this):
# 1. Add root to queue
# 2. While queue is not empty:
#    a. Process all nodes at the CURRENT level (loop over queue size)
#    b. For each node, add its children to the queue
#    c. Move to the next level
#
# MENTAL MODEL:
# Imagine ripples spreading out from a stone dropped in water.
# Each ripple is a level. BFS visits all nodes in one ripple
# before moving to the next.
#
# ============================================================
# SETUP: Binary tree node
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def make_tree():
    # Builds this tree:
    #        3
    #       / \
    #      9  20
    #        /  \
    #       15   7
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    return root


# ============================================================
# CLASSIC EXAMPLE 1: Level order traversal (return list of levels)
# ============================================================

def level_order(root: TreeNode) -> list[list[int]]:
    if not root:
        return []

    result = []
    queue = deque([root])   # start with just the root

    while queue:
        level_size = len(queue)   # how many nodes are at THIS level
        current_level = []

        for _ in range(level_size):   # process exactly this level's nodes
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)   # add children for the NEXT level
            if node.right:
                queue.append(node.right)

        result.append(current_level)

    return result

root = make_tree()
print(level_order(root))   # → [[3], [9, 20], [15, 7]]


# ============================================================
# CLASSIC EXAMPLE 2: Right side view
# (what you see if you look at the tree from the right)
# = the LAST node at each level
# ============================================================

def right_side_view(root: TreeNode) -> list[int]:
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)

        for i in range(level_size):
            node = queue.popleft()

            if i == level_size - 1:
                result.append(node.val)   # only save the LAST node of each level

            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)

    return result

print(right_side_view(root))   # → [3, 20, 7]


# ============================================================
# CLASSIC EXAMPLE 3: Minimum depth of binary tree
# (shortest path from root to a leaf)
# BFS is PERFECT for this — first leaf we hit is guaranteed shortest
# ============================================================

def min_depth(root: TreeNode) -> int:
    if not root:
        return 0

    queue = deque([(root, 1)])   # store (node, depth) pairs

    while queue:
        node, depth = queue.popleft()

        # A leaf node has no children — this is the shallowest leaf
        if not node.left and not node.right:
            return depth   # BFS guarantees this is the minimum

        if node.left:  queue.append((node.left,  depth + 1))
        if node.right: queue.append((node.right, depth + 1))

    return 0

print(min_depth(root))   # → 2 (path: 3 → 9)


# ============================================================
# CLASSIC EXAMPLE 4: Zigzag level order
# (alternate between left-to-right and right-to-left per level)
# ============================================================

def zigzag_level_order(root: TreeNode) -> list[list[int]]:
    if not root:
        return []

    result = []
    queue = deque([root])
    left_to_right = True   # flag that flips each level

    while queue:
        level_size = len(queue)
        current_level = deque()   # use deque so we can append to either end

        for _ in range(level_size):
            node = queue.popleft()

            if left_to_right:
                current_level.append(node.val)       # add to the right
            else:
                current_level.appendleft(node.val)   # add to the left (reverse order)

            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)

        result.append(list(current_level))
        left_to_right = not left_to_right   # flip direction

    return result

print(zigzag_level_order(root))   # → [[3], [20, 9], [15, 7]]


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Find the MAXIMUM depth of a binary tree using BFS.
#    (LeetCode #104) — same as min_depth but return level count.
#
# 2. Find the AVERAGE value at each level of the tree.
#    (LeetCode #637) — sum up each level, divide by level_size.
#
# MEDIUM:
# 3. Given a binary tree, find all nodes that are "cousins"
#    (same depth, different parents). (LeetCode #993)
#    Hint: track (node, parent, depth) in the queue.
#
# 4. Connect all nodes at the same level with a "next" pointer
#    pointing to the node immediately to its right.
#    (LeetCode #116) — classic BFS application.
#
# 5. Given a binary tree and a target sum, find ALL root-to-leaf
#    paths that sum to target. (LeetCode #113 — Path Sum II)
#    Note: this one can also be done with DFS (see file 07).
#
# HARDER:
# 6. Word Ladder: given beginWord, endWord, and a word list,
#    find the shortest transformation sequence where each step
#    changes exactly one letter. (LeetCode #127)
#    Hint: BFS on a graph where edges = one-letter differences.
#
