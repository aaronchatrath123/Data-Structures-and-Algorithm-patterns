# ============================================================
# PATTERN: GREEDY ALGORITHMS
# ============================================================
#
# WHAT IS IT?
# At each step, make the LOCALLY OPTIMAL choice — the one that
# looks best RIGHT NOW — without reconsidering past decisions.
# No backtracking, no DP table. Just one pass, one decision per step.
#
# WHEN DOES GREEDY WORK?
# Not always — greedy fails when local best != global best.
# It works when the problem has the GREEDY CHOICE PROPERTY:
#   "A globally optimal solution can always be reached by
#    making locally optimal choices."
# Usually proven by an "exchange argument": if you make a
# different choice, you can always swap it with the greedy choice
# and do no worse.
#
# WHEN TO SUSPECT GREEDY?
# - Optimization (min/max) problems where you process items in some order
# - Scheduling problems
# - "Always pick the best available option" intuition
# - Keywords: "minimum", "maximum", "earliest deadline",
#   "interval scheduling", "jump game", "gas station"
#
# MENTAL MODEL:
# You're hiking and want to reach the highest peak.
# Greedy = always walk uphill. This works on some hills
# but fails if you need to go down first to reach a higher peak.
# Before using greedy, convince yourself that "going down" is never needed.
#
# ============================================================
# CLASSIC EXAMPLE 1: Jump Game
# Can you reach the last index? Each element = max jump length.
# ============================================================

def can_jump(nums: list[int]) -> bool:
    max_reach = 0   # farthest index reachable so far

    for i, jump in enumerate(nums):
        if i > max_reach:
            return False        # can't even reach this position
        max_reach = max(max_reach, i + jump)  # greedily extend max reach

    return True

print(can_jump([2,3,1,1,4]))   # True
print(can_jump([3,2,1,0,4]))   # False


# ============================================================
# CLASSIC EXAMPLE 2: Jump Game II — Minimum jumps to reach end
# ============================================================

def jump(nums: list[int]) -> int:
    jumps = 0
    current_end = 0    # the farthest we can reach with 'jumps' jumps
    farthest = 0       # the farthest we COULD reach with one more jump

    for i in range(len(nums) - 1):   # don't need to jump FROM the last position
        farthest = max(farthest, i + nums[i])
        if i == current_end:         # we've exhausted the current jump level
            jumps += 1
            current_end = farthest   # make the jump to the farthest reachable

    return jumps

print(jump([2,3,1,1,4]))   # → 2  (0→1→4 or 0→3→4)
print(jump([2,3,0,1,4]))   # → 2


# ============================================================
# CLASSIC EXAMPLE 3: Activity Selection (Interval Scheduling)
# Given intervals, select the MAXIMUM number of non-overlapping ones.
# Greedy: always pick the interval that ENDS earliest.
# Why? Finishing early leaves the most room for future intervals.
# ============================================================

def activity_selection(intervals: list[list[int]]) -> int:
    intervals.sort(key=lambda x: x[1])   # sort by END time
    count = 1
    last_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start >= last_end:    # doesn't overlap
            count += 1
            last_end = end

    return count

print(activity_selection([[1,4],[3,5],[0,6],[5,7],[3,9],[5,9],[6,10],[8,11],[8,12],[2,14],[12,16]]))
# → 4


# ============================================================
# CLASSIC EXAMPLE 4: Gas Station
# Can you complete a circular route? If yes, where do you start?
# Key insight: if total gas >= total cost, a solution exists.
# The starting point is wherever the running sum first goes negative.
# ============================================================

def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    total = 0     # total gas surplus (determines if a solution exists)
    running = 0   # running surplus from the current starting point
    start = 0     # candidate starting station

    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total += diff
        running += diff

        if running < 0:
            # Can't reach next station from 'start' — try starting fresh at i+1
            start = i + 1
            running = 0

    return start if total >= 0 else -1   # -1 if no valid solution

print(can_complete_circuit([1,2,3,4,5],[3,4,5,1,2]))   # → 3
print(can_complete_circuit([2,3,4],[3,4,3]))             # → -1


# ============================================================
# CLASSIC EXAMPLE 5: Task Scheduler
# Arrange tasks with cooldown n between same task types.
# Greedy: always schedule the MOST FREQUENT remaining task.
# ============================================================
import heapq
from collections import Counter, deque

def least_interval(tasks: list[str], n: int) -> int:
    freq = Counter(tasks)
    max_heap = [-count for count in freq.values()]  # max-heap via negation
    heapq.heapify(max_heap)

    time = 0
    cooldown = deque()   # (available_time, count)

    while max_heap or cooldown:
        time += 1

        if max_heap:
            count = heapq.heappop(max_heap) + 1   # do the task (reduce count)
            if count < 0:
                cooldown.append((time + n, count))  # goes on cooldown

        if cooldown and cooldown[0][0] == time:
            heapq.heappush(max_heap, cooldown.popleft()[1])

    return time

print(least_interval(['A','A','A','B','B','B'], n=2))   # → 8 (A→B→idle→A→B→idle→A→B)


# ============================================================
# CLASSIC EXAMPLE 6: Partition Labels
# Partition a string so each letter appears in only one part.
# Maximize the number of parts.
# Greedy: extend each partition to the last occurrence of all chars seen.
# ============================================================

def partition_labels(s: str) -> list[int]:
    last = {char: i for i, char in enumerate(s)}  # last occurrence of each char
    result = []
    start = end = 0

    for i, char in enumerate(s):
        end = max(end, last[char])    # extend end to cover all occurrences of char
        if i == end:                  # we've covered all chars in current partition
            result.append(end - start + 1)
            start = i + 1

    return result

print(partition_labels("ababcbacadefegdehijhklij"))   # → [9, 7, 8]


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Assign Cookies: give cookies to greedy children.
#    Each child has a greed factor g; a cookie of size s satisfies
#    the child if s >= g. Maximize satisfied children. (LeetCode #455)
#    Hint: sort both arrays, match smallest sufficient cookie to greediest child.
#
# 2. Lemonade Change: can you always give correct change?
#    Customers pay $5, $10, or $20 for a $5 lemonade. (LeetCode #860)
#    Hint: always prefer to give $10 as change before $5 (save $5s).
#
# MEDIUM:
# 3. Non-overlapping Intervals: remove minimum intervals so none overlap.
#    (LeetCode #435) — same as activity selection: keep max non-overlapping,
#    answer = total - kept.
#
# 4. Boats to Save People: each boat holds 2 people up to weight limit.
#    Minimize boats. (LeetCode #881)
#    Hint: sort, use two pointers. Try pairing heaviest with lightest.
#
# 5. Minimum Number of Arrows to Burst Balloons. (LeetCode #452)
#    Hint: sort by end, one arrow at end of first balloon bursts all
#    overlapping balloons greedily.
#
# HARDER:
# 6. IPO: maximize capital by doing at most k projects.
#    Each project has profit and min_capital requirement. (LeetCode #502)
#    Hint: min-heap by capital, max-heap by profit. At each step,
#    unlock all affordable projects, pick most profitable.
#
# 7. Candy: children in a line, each gets at least 1 candy.
#    Higher-rated children get more candy than neighbors. (LeetCode #135)
#    Hint: two passes — left-to-right and right-to-left.
#
