# ============================================================
# PATTERN: TOPOLOGICAL SORT
# ============================================================
#
# WHAT IS IT?
# A topological sort orders nodes in a DIRECTED ACYCLIC GRAPH (DAG)
# such that for every directed edge u → v, node u comes before v.
# Think of it as: respecting all dependencies when scheduling tasks.
#
# ONLY WORKS ON DAGs — if there's a cycle, no valid ordering exists.
#
# TWO ALGORITHMS:
# 1. Kahn's Algorithm (BFS-based): use in-degrees + queue
# 2. DFS-based: DFS and push nodes to a stack after all children are done
#
# WHEN TO USE IT?
# - Course prerequisites / task scheduling
# - Build system dependency ordering
# - Any "must do X before Y" problem
# - Keywords: "prerequisites", "order", "dependencies",
#   "schedule", "before/after", "DAG"
#
# MENTAL MODEL:
# Imagine getting dressed. You must put on socks before shoes.
# You must put on underwear before pants.
# Topological sort gives you ONE valid order to dress yourself
# while respecting all the "must come before" rules.
#
# ============================================================
# APPROACH 1: Kahn's Algorithm (BFS with in-degrees)
# In-degree = number of incoming edges to a node
# Nodes with in-degree 0 have no dependencies → start there
# ============================================================

from collections import defaultdict, deque

def topo_sort_bfs(num_nodes: int, edges: list[list[int]]) -> list[int]:
    # Build adjacency list and count in-degrees
    adj = defaultdict(list)
    in_degree = [0] * num_nodes

    for u, v in edges:
        adj[u].append(v)
        in_degree[v] += 1   # v has one more prerequisite

    # Start with all nodes that have no prerequisites
    queue = deque([i for i in range(num_nodes) if in_degree[i] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in adj[node]:
            in_degree[neighbor] -= 1   # we "completed" this node, remove its edge
            if in_degree[neighbor] == 0:
                queue.append(neighbor)  # neighbor's last prerequisite is done

    # If we processed all nodes, a valid ordering exists
    # If not, there's a cycle (some nodes never reached in-degree 0)
    return order if len(order) == num_nodes else []

# Example: 0→1, 0→2, 1→3, 2→3
print(topo_sort_bfs(4, [[0,1],[0,2],[1,3],[2,3]]))  # → [0, 1, 2, 3] or [0, 2, 1, 3]


# ============================================================
# APPROACH 2: DFS-based topological sort
# Post-order DFS: push to stack AFTER processing all descendants
# Then reverse the stack for the final order
# ============================================================

def topo_sort_dfs(num_nodes: int, edges: list[list[int]]) -> list[int]:
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)

    visited = set()
    cycle_check = set()   # nodes in current DFS path
    result = []
    has_cycle = [False]

    def dfs(node):
        if has_cycle[0]:
            return
        if node in cycle_check:
            has_cycle[0] = True    # found a back edge → cycle!
            return
        if node in visited:
            return                 # already fully processed

        cycle_check.add(node)

        for neighbor in adj[node]:
            dfs(neighbor)

        cycle_check.remove(node)
        visited.add(node)
        result.append(node)         # add AFTER all descendants → post-order

    for node in range(num_nodes):
        if node not in visited:
            dfs(node)

    if has_cycle[0]:
        return []

    return result[::-1]   # reverse gives correct topological order

print(topo_sort_dfs(4, [[0,1],[0,2],[1,3],[2,3]]))


# ============================================================
# CLASSIC APPLICATION 1: Course Schedule
# Can you finish all courses given prerequisites?
# = Is the graph a DAG (no cycle)?
# ============================================================

def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    adj = defaultdict(list)
    in_degree = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1

    queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1
        for next_course in adj[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return completed == num_courses   # True if no cycle

print(can_finish(2, [[1,0]]))          # True  (take 0, then 1)
print(can_finish(2, [[1,0],[0,1]]))    # False (circular dependency)


# ============================================================
# CLASSIC APPLICATION 2: Course Schedule II
# Return one valid order to take all courses (or [] if impossible)
# ============================================================

def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    adj = defaultdict(list)
    in_degree = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1

    queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
    order = []

    while queue:
        course = queue.popleft()
        order.append(course)
        for next_course in adj[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return order if len(order) == num_courses else []

print(find_order(4, [[1,0],[2,0],[3,1],[3,2]]))   # → [0,1,2,3] or [0,2,1,3]


# ============================================================
# CLASSIC APPLICATION 3: Alien Dictionary
# Given sorted list of alien words, determine the character order
# ============================================================

def alien_order(words: list[str]) -> str:
    # Build graph from adjacent words
    adj = defaultdict(set)
    in_degree = {char: 0 for word in words for char in word}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i+1]
        min_len = min(len(w1), len(w2))

        # Invalid if w1 is longer than w2 and w2 is a prefix of w1
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""

        for j in range(min_len):
            if w1[j] != w2[j]:
                if w2[j] not in adj[w1[j]]:
                    adj[w1[j]].add(w2[j])
                    in_degree[w2[j]] += 1
                break   # only the first differing character tells us the ordering

    # Kahn's algorithm
    queue = deque([c for c in in_degree if in_degree[c] == 0])
    result = []

    while queue:
        c = queue.popleft()
        result.append(c)
        for neighbor in adj[c]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return ''.join(result) if len(result) == len(in_degree) else ""

print(alien_order(["wrt","wrf","er","ett","rftt"]))   # → "wertf"


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given tasks and their dependencies, find the order to finish them.
#    (Same as Course Schedule II, just different framing.)
#
# 2. Detect if a directed graph has a cycle.
#    (Already shown above — Kahn's: if order length != num_nodes)
#
# MEDIUM:
# 3. Parallel Courses: given N courses and dependencies, what's the
#    minimum number of semesters to complete all courses?
#    (LeetCode #1136) — Kahn's but track the level/depth.
#
# 4. Find all possible topological orderings of a DAG.
#    Hint: backtracking — at each step, try all nodes with in-degree 0.
#
# HARDER:
# 5. Sequence Reconstruction: check if a sequence is the ONLY
#    topological sort of a graph. (LeetCode #444)
#    Hint: at every step during Kahn's, queue must have exactly 1 node.
#
# 6. Minimum Height Trees: find roots of trees with minimum height.
#    (LeetCode #310) — topological sort from leaves inward.
#    Hint: repeatedly remove leaf nodes (degree 1) until 1-2 remain.
#
