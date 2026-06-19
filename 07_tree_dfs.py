# ============================================================
# PATTERN: TREE DFS (Depth-First Search)
# ============================================================
#
# WHAT IS IT?
# Go as DEEP as possible down one branch before backtracking
# and trying another branch. Uses RECURSION (or a stack).
#
# THREE ORDERINGS (which order you visit root vs children):
#   Pre-order:  root → left → right  (good for copying/serializing)
#   In-order:   left → root → right  (gives SORTED output for BST!)
#   Post-order: left → right → root  (good for deleting/evaluating)
#
# WHEN TO USE IT?
# - Path-related problems (root-to-leaf paths, path sums)
# - Checking tree properties (balanced, symmetric, same tree)
# - BST operations (validate, search, insert)
# - Accumulating values from children before using at parent
# - Keywords: "path", "sum", "depth", "height", "validate BST",
#   "serialize", "lowest common ancestor"
#
# MENTAL MODEL:
# DFS is like exploring a maze — go as far as you can down
# one corridor before backtracking. Recursion handles the
# backtracking automatically via the call stack.
#
# ============================================================
# SETUP: Binary tree node
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def make_tree():
    #       5
    #      / \
    #     4   8
    #    /   / \
    #   11  13   4
    #  /  \       \
    # 7    2       1
    root = TreeNode(5)
    root.left = TreeNode(4)
    root.right = TreeNode(8)
    root.left.left = TreeNode(11)
    root.right.left = TreeNode(13)
    root.right.right = TreeNode(4)
    root.left.left.left = TreeNode(7)
    root.left.left.right = TreeNode(2)
    root.right.right.right = TreeNode(1)
    return root


# ============================================================
# THE THREE ORDERINGS
# ============================================================

def preorder(root):   # root → left → right
    if not root: return []
    return [root.val] + preorder(root.left) + preorder(root.right)

def inorder(root):    # left → root → right
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def postorder(root):  # left → right → root
    if not root: return []
    return postorder(root.left) + postorder(root.right) + [root.val]


# ============================================================
# CLASSIC EXAMPLE 1: Find all root-to-leaf paths that sum to target
# ============================================================

def path_sum(root: TreeNode, target: int) -> list[list[int]]:
    result = []

    def dfs(node, remaining, path):
        if not node:
            return

        path.append(node.val)          # add current node to path
        remaining -= node.val

        # Leaf node AND remaining sum is 0 → found a valid path
        if not node.left and not node.right and remaining == 0:
            result.append(list(path))  # copy the path (not a reference!)

        dfs(node.left,  remaining, path)
        dfs(node.right, remaining, path)

        path.pop()   # BACKTRACK — remove this node before going up

    dfs(root, target, [])
    return result

root = make_tree()
print(path_sum(root, 22))   # → [[5,4,11,2], [5,8,4,1]]  (both sum to 22)


# ============================================================
# CLASSIC EXAMPLE 2: Maximum depth (height) of a binary tree
# Post-order: compute children's depths first, then add 1 for current
# ============================================================

def max_depth(root: TreeNode) -> int:
    if not root:
        return 0   # base case: empty node has height 0

    left_depth  = max_depth(root.left)
    right_depth = max_depth(root.right)

    return 1 + max(left_depth, right_depth)  # current node adds 1

print(max_depth(root))   # → 4


# ============================================================
# CLASSIC EXAMPLE 3: Validate a Binary Search Tree
# BST rule: ALL nodes in left subtree < current < ALL in right subtree
# Trick: pass min/max BOUNDS down as you recurse
# ============================================================

def is_valid_bst(root: TreeNode) -> bool:
    def dfs(node, min_val, max_val):
        if not node:
            return True   # empty nodes are valid

        if not (min_val < node.val < max_val):
            return False  # violates BST property

        # Left child must be < node.val (update max_val)
        # Right child must be > node.val (update min_val)
        return dfs(node.left,  min_val,    node.val) and \
               dfs(node.right, node.val,   max_val)

    return dfs(root, float('-inf'), float('inf'))

# Build a valid BST:   4
#                     / \
#                    2   6
bst = TreeNode(4, TreeNode(2), TreeNode(6))
print(is_valid_bst(bst))   # True

# Invalid: 5 is in left subtree of 4 but 5 > 4
bad = TreeNode(4, TreeNode(5), TreeNode(6))
print(is_valid_bst(bad))   # False


# ============================================================
# CLASSIC EXAMPLE 4: Lowest Common Ancestor (LCA)
# Find the deepest node that is an ancestor of BOTH p and q.
# ============================================================

def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    if not root:
        return None

    # If current node IS p or q, it's the LCA (or part of the answer)
    if root == p or root == q:
        return root

    left  = lowest_common_ancestor(root.left,  p, q)
    right = lowest_common_ancestor(root.right, p, q)

    # If p found in one subtree and q in the other → current node is LCA
    if left and right:
        return root

    # Otherwise, the answer is wherever we found something
    return left if left else right


# ============================================================
# CLASSIC EXAMPLE 5: Diameter of a binary tree
# Diameter = longest path between any two nodes (may not pass root)
# ============================================================

def diameter_of_binary_tree(root: TreeNode) -> int:
    max_diameter = [0]   # use list to mutate inside nested function

    def height(node):
        if not node:
            return 0

        left_h  = height(node.left)
        right_h = height(node.right)

        # Diameter through this node = left height + right height
        max_diameter[0] = max(max_diameter[0], left_h + right_h)

        return 1 + max(left_h, right_h)   # return height to parent

    height(root)
    return max_diameter[0]

simple = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(diameter_of_binary_tree(simple))   # → 3  (path: 4→2→1→3 or 5→2→1→3)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Check if two binary trees are IDENTICAL (same structure and values).
#    (LeetCode #100 — Same Tree)
#    Hint: base cases are both None → True, one None → False.
#
# 2. Check if a binary tree is SYMMETRIC (mirror of itself).
#    (LeetCode #101)
#    Hint: write a helper is_mirror(left, right) that checks recursively.
#
# MEDIUM:
# 3. Given a BST and a value, return the in-order successor
#    (smallest node with value > given). (LeetCode #285)
#    Hint: use BST property to navigate without visiting all nodes.
#
# 4. Flatten a binary tree to a linked list IN-PLACE (pre-order).
#    (LeetCode #114)
#    Hint: post-order → flatten left, flatten right, then rewire.
#
# 5. Count the number of "good nodes" in a binary tree.
#    (LeetCode #1448 — a node is "good" if no node on its path from
#    root has a greater value)
#    Hint: pass max_so_far down as you recurse.
#
# HARDER:
# 6. Binary Tree Maximum Path Sum — find the max sum of any path
#    (can start and end at any node). (LeetCode #124)
#    Hint: similar to diameter — track global max, return only the
#    best single-direction path to parent.
#
