# ============================================================
# PATTERN: UNION-FIND (Disjoint Set Union / DSU)
# ============================================================
#
# WHAT IS IT?
# A data structure that efficiently tracks which elements belong
# to the same GROUP (connected component). Supports two operations:
#   find(x)       → which group does x belong to? (returns group ID)
#   union(x, y)   → merge the groups of x and y
#
# WHEN TO USE IT?
# - Detecting if two nodes are in the same connected component
# - Counting connected components
# - Detecting cycles in an undirected graph
# - Network connectivity (are A and B connected?)
# - Keywords: "connected", "same component", "group", "union",
#   "redundant connection", "accounts merge", "friend circles"
#
# WHY IS IT FAST?
# Two optimizations make it nearly O(1) per operation:
# 1. PATH COMPRESSION: when finding root, flatten the tree
# 2. UNION BY RANK: always attach smaller tree under larger tree
#
# COMPARISON WITH DFS/BFS:
# Both can answer "are A and B connected?"
# But Union-Find handles DYNAMIC connectivity — you can keep
# adding edges and query connectivity at any point.
#
# MENTAL MODEL:
# Think of party groups. Each person starts in their own group.
# When two people shake hands, their groups MERGE.
# "find" tells you the group leader (representative).
# "union" makes two groups share the same leader.
#
# ============================================================
# IMPLEMENTATION: Union-Find class
# ============================================================

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))  # each node is its own parent initially
        self.rank   = [0] * n         # rank/size for union by rank
        self.count  = n               # number of connected components

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            # PATH COMPRESSION: make every node point directly to root
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py:
            return False   # already in the same component (would create a cycle)

        # UNION BY RANK: attach smaller tree under larger tree
        if self.rank[px] < self.rank[py]:
            px, py = py, px        # ensure px has higher rank
        self.parent[py] = px      # attach py's tree under px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1     # increase rank when trees are equal

        self.count -= 1   # two components merged into one
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


# ============================================================
# CLASSIC EXAMPLE 1: Number of Connected Components
# ============================================================

def count_components(n: int, edges: list[list[int]]) -> int:
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.count

print(count_components(5, [[0,1],[1,2],[3,4]]))   # → 2
print(count_components(5, [[0,1],[1,2],[2,3],[3,4]]))  # → 1


# ============================================================
# CLASSIC EXAMPLE 2: Detect Cycle in Undirected Graph
# If union returns False (nodes already connected), it's a cycle.
# ============================================================

def has_cycle(n: int, edges: list[list[int]]) -> bool:
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):   # already connected → this edge creates a cycle
            return True
    return False

print(has_cycle(4, [[0,1],[1,2],[2,3],[3,0]]))   # True  (0-1-2-3-0)
print(has_cycle(3, [[0,1],[1,2]]))               # False


# ============================================================
# CLASSIC EXAMPLE 3: Redundant Connection
# Find the edge that creates a cycle in an undirected graph.
# ============================================================

def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    n = len(edges)
    uf = UnionFind(n + 1)   # nodes are 1-indexed

    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]   # this edge connects already-connected nodes

    return []

print(find_redundant_connection([[1,2],[1,3],[2,3]]))   # → [2, 3]
print(find_redundant_connection([[1,2],[2,3],[3,4],[1,4],[1,5]]))  # → [1, 4]


# ============================================================
# CLASSIC EXAMPLE 4: Number of Islands (Union-Find version)
# Alternative to the DFS flood-fill approach.
# ============================================================

def num_islands_uf(grid: list[list[str]]) -> int:
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    # Count land cells initially
    n = rows * cols
    uf = UnionFind(n)
    # Start count = number of land cells (we'll union them, decreasing count)
    land_count = sum(1 for r in range(rows) for c in range(cols) if grid[r][c] == '1')
    uf.count = land_count

    def idx(r, c):
        return r * cols + c   # convert 2D coords to 1D index

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                for dr, dc in [(0,1),(1,0)]:   # only check right and down (avoid duplicates)
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                        uf.union(idx(r, c), idx(nr, nc))

    return uf.count

grid = [
    ['1','1','0','0','0'],
    ['1','1','0','0','0'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1'],
]
print(num_islands_uf(grid))   # → 3


# ============================================================
# CLASSIC EXAMPLE 5: Accounts Merge
# Merge accounts that share an email address.
# ============================================================

def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    from collections import defaultdict

    email_to_id = {}   # email → account ID (first owner index)
    uf = UnionFind(len(accounts))

    for i, account in enumerate(accounts):
        for email in account[1:]:   # skip the name
            if email in email_to_id:
                uf.union(i, email_to_id[email])   # merge with previous owner
            else:
                email_to_id[email] = i

    # Group emails by their root account
    groups = defaultdict(set)
    for email, acct_id in email_to_id.items():
        root = uf.find(acct_id)
        groups[root].add(email)

    # Build result: [name, sorted emails]
    return [[accounts[root][0]] + sorted(emails) for root, emails in groups.items()]

accounts = [
    ["John","johnsmith@mail.com","john_newyork@mail.com"],
    ["John","johnsmith@mail.com","john00@mail.com"],
    ["Mary","mary@mail.com"],
    ["John","johnnybravo@mail.com"],
]
for account in accounts_merge(accounts):
    print(account)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Find if Path Exists in Graph. (LeetCode #1971)
#    Build union-find, union all edges, then check connected(source, dest).
#
# 2. Friend Circles: n students, given an adjacency matrix, count
#    groups of directly/indirectly connected students. (LeetCode #547)
#
# MEDIUM:
# 3. Graph Valid Tree: given n nodes and edges, is it a valid tree?
#    (LeetCode #261) — A tree has exactly n-1 edges AND no cycles.
#
# 4. Most Stones Removed: remove max stones from a grid where a stone
#    can be removed if another stone shares its row or column.
#    (LeetCode #947) — Union stones sharing row/col, count components.
#
# HARDER:
# 5. Smallest String with Swaps: given pairs of indices you can swap,
#    return the lexicographically smallest string possible.
#    (LeetCode #1202) — Union pairs, sort each component separately.
#
# 6. Swim in Rising Water: given a grid of elevations, find minimum
#    time to swim from (0,0) to (n-1,n-1). (LeetCode #778)
#    Hint: sort all cells by elevation, union cells as water rises,
#    stop when (0,0) and (n-1,n-1) are connected.
#
