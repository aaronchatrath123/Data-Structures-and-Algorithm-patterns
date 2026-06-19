# ============================================================
# PATTERN: GRAPH TRAVERSAL (BFS + DFS on graphs)
# ============================================================
#
# WHAT IS IT?
# A graph is a set of NODES (vertices) connected by EDGES.
# Unlike trees, graphs can have CYCLES, multiple paths, and
# disconnected components.
#
# REPRESENTATIONS:
# 1. Adjacency List: dict/list of neighbors → most common in interviews
# 2. Adjacency Matrix: 2D grid where matrix[i][j] = edge weight
# 3. Edge List: [(u, v), ...] → common input format
# 4. Implicit graph: 2D grid where adjacent cells are neighbors
#
# KEY DIFFERENCE from trees: you MUST track VISITED nodes
# to avoid infinite loops when cycles exist.
#
# WHEN TO USE BFS on graphs?
# - Shortest path in UNWEIGHTED graph (# of edges)
# - Level-by-level exploration
#
# WHEN TO USE DFS on graphs?
# - Detecting cycles
# - Finding connected components
# - Topological sort (see file 12)
# - Path existence
#
# ============================================================
# EXAMPLE 1: BFS — Shortest Path in unweighted graph
# ============================================================
from collections import deque

def bfs_shortest_path(graph: dict, start: int, end: int) -> int:
    if start == end:
        return 0

    visited = {start}
    queue = deque([(start, 0)])   # (node, distance)

    while queue:
        node, dist = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor == end:
                return dist + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

    return -1   # no path found

graph = {0: [1, 2], 1: [3], 2: [3, 4], 3: [5], 4: [5], 5: []}
print(bfs_shortest_path(graph, 0, 5))   # → 3


# ============================================================
# EXAMPLE 2: DFS — Number of Connected Components
# ============================================================

def count_components(n: int, edges: list[list[int]]) -> int:
    # Build adjacency list
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)   # undirected

    visited = set()
    count = 0

    def dfs(node):
        visited.add(node)
        for neighbor in adj[node]:
            if neighbor not in visited:
                dfs(neighbor)

    for node in range(n):
        if node not in visited:
            dfs(node)      # explore the whole component
            count += 1     # found a new disconnected component

    return count

print(count_components(5, [[0,1],[1,2],[3,4]]))   # → 2


# ============================================================
# EXAMPLE 3: CLASSIC — Number of Islands
# 2D grid: '1' = land, '0' = water. Count islands (connected land groups).
# This is DFS/BFS on an implicit graph (grid neighbors = edges).
# ============================================================

def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '#'   # mark as visited (mutate the grid)
        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)   # flood-fill the entire island
                count += 1

    return count

grid = [
    ['1','1','0','0','0'],
    ['1','1','0','0','0'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1'],
]
print(num_islands(grid))   # → 3


# ============================================================
# EXAMPLE 4: Cycle Detection in a DIRECTED graph
# Use DFS with three states: unvisited, in-progress, done.
# If we hit an "in-progress" node → cycle detected.
# ============================================================

def has_cycle_directed(n: int, edges: list[list[int]]) -> bool:
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)

    # 0 = unvisited, 1 = currently in DFS stack, 2 = fully processed
    state = [0] * n

    def dfs(node):
        if state[node] == 1:   # found a back edge → cycle!
            return True
        if state[node] == 2:   # already fully explored, no cycle here
            return False

        state[node] = 1   # mark as in-progress
        for neighbor in adj[node]:
            if dfs(neighbor):
                return True
        state[node] = 2   # mark as done
        return False

    return any(dfs(node) for node in range(n) if state[node] == 0)

print(has_cycle_directed(4, [[0,1],[1,2],[2,3],[3,1]]))   # True  (1→2→3→1)
print(has_cycle_directed(3, [[0,1],[1,2]]))               # False


# ============================================================
# EXAMPLE 5: Dijkstra's Algorithm — Shortest path in WEIGHTED graph
# Use a min-heap: always process the closest unvisited node.
# (Only works when all edge weights are NON-NEGATIVE)
# ============================================================
import heapq

def dijkstra(graph: dict, start: int) -> dict:
    # graph = {node: [(neighbor, weight), ...]}
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    heap = [(0, start)]   # (distance, node)

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue   # outdated entry, skip

        for neighbor, weight in graph.get(node, []):
            new_dist = d + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return dist

weighted_graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}
print(dijkstra(weighted_graph, 0))   # → {0:0, 1:3, 2:1, 3:4}


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given a graph, return True if you can travel from source to dest.
#    (LeetCode #1971 — Find if Path Exists)
#
# 2. Given a grid where 0=fresh orange, 1=rotten orange, find
#    how many minutes until all oranges rot (or -1 if impossible).
#    (LeetCode #994 — Rotting Oranges)
#    Hint: BFS starting from ALL rotten oranges simultaneously.
#
# MEDIUM:
# 3. Clone Graph: deep copy a graph. (LeetCode #133)
#    Hint: DFS/BFS, use a dict {original: clone} to avoid revisiting.
#
# 4. Course Schedule: given n courses and prerequisites, can you
#    complete all courses? (LeetCode #207)
#    Hint: cycle detection in a directed graph.
#
# 5. Pacific Atlantic Water Flow: rain water can flow to ocean if
#    neighbor is <= current height. Find cells that flow to BOTH oceans.
#    (LeetCode #417) — BFS/DFS from both ocean borders inward.
#
# HARDER:
# 6. Word Ladder (LeetCode #127) — BFS shortest path where each step
#    changes one letter and result must be in wordList.
#
# 7. Network Delay Time: given weighted directed graph and a source,
#    find the time for signal to reach ALL nodes. (LeetCode #743)
#    Hint: Dijkstra's algorithm.
#
# 8. Walls and Gates: fill a grid with distances to nearest gate.
#    (LeetCode #286) — multi-source BFS starting from all gates.
#
