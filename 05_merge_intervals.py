# ============================================================
# PATTERN: MERGE INTERVALS
# ============================================================
#
# WHAT IS IT?
# You have a list of intervals (each a [start, end] pair).
# You need to combine overlapping ones, insert new ones, or
# find gaps/conflicts between them.
#
# WHEN TO USE IT?
# - Keywords: "intervals", "meetings", "schedules", "ranges",
#   "overlapping", "merge", "insert", "free time"
#
# THE KEY INSIGHT:
# Sort by start time first. Then scan left to right.
# Two intervals [a, b] and [c, d] OVERLAP if c <= b.
#   (new one starts BEFORE the previous one ends)
# When they overlap, merge by taking max(b, d) as the new end.
#
# MENTAL MODEL:
# Think of calendar events. If two meetings overlap, merge them
# into one longer block. Sort by start time, then walk through.
#
# ============================================================
# CLASSIC EXAMPLE 1: Merge all overlapping intervals
# Input:  [[1,3],[2,6],[8,10],[15,18]]
# Output: [[1,6],[8,10],[15,18]]
# ============================================================

def merge(intervals: list[list[int]]) -> list[list[int]]:
    # Step 1: sort by start time
    intervals.sort(key=lambda x: x[0])

    merged = [intervals[0]]  # start with the first interval

    for start, end in intervals[1:]:
        last_end = merged[-1][1]   # the end of the last merged interval

        if start <= last_end:
            # OVERLAP: extend the current interval's end if needed
            merged[-1][1] = max(last_end, end)
        else:
            # NO OVERLAP: just add this interval as a new entry
            merged.append([start, end])

    return merged

print(merge([[1,3],[2,6],[8,10],[15,18]]))  # → [[1,6],[8,10],[15,18]]
print(merge([[1,4],[4,5]]))                 # → [[1,5]]  (touching = overlapping)


# ============================================================
# CLASSIC EXAMPLE 2: Insert a new interval into a sorted list
# Input:  [[1,3],[6,9]], newInterval = [2,5]
# Output: [[1,5],[6,9]]
# ============================================================

def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    result = []
    i = 0
    n = len(intervals)
    start, end = new_interval

    # Phase 1: add all intervals that END before the new one STARTS (no overlap)
    while i < n and intervals[i][1] < start:
        result.append(intervals[i])
        i += 1

    # Phase 2: merge all intervals that overlap with the new interval
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])  # expand new interval leftward if needed
        end   = max(end,   intervals[i][1])  # expand new interval rightward if needed
        i += 1
    result.append([start, end])  # add the merged interval

    # Phase 3: add all remaining intervals (they start after new interval ends)
    while i < n:
        result.append(intervals[i])
        i += 1

    return result

print(insert([[1,3],[6,9]], [2,5]))          # → [[1,5],[6,9]]
print(insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]))  # → [[1,2],[3,10],[12,16]]


# ============================================================
# CLASSIC EXAMPLE 3: Meeting Rooms — can a person attend all meetings?
# If any two meetings overlap → False
# ============================================================

def can_attend_all(intervals: list[list[int]]) -> bool:
    intervals.sort(key=lambda x: x[0])

    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False  # new meeting starts before previous ends

    return True

print(can_attend_all([[0,30],[5,10],[15,20]]))  # False (0-30 overlaps with 5-10)
print(can_attend_all([[7,10],[2,4]]))           # True


# ============================================================
# VARIANT: Minimum meeting rooms needed (how many rooms at peak?)
# ============================================================
import heapq

def min_meeting_rooms(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0

    intervals.sort(key=lambda x: x[0])  # sort by start time
    heap = []  # min-heap of END times of ongoing meetings

    for start, end in intervals:
        if heap and heap[0] <= start:
            # A room is free (earliest-ending meeting ends before this one starts)
            heapq.heapreplace(heap, end)  # reuse that room
        else:
            heapq.heappush(heap, end)     # need a new room

    return len(heap)  # number of rooms in use = minimum rooms needed

print(min_meeting_rooms([[0,30],[5,10],[15,20]]))  # → 2
print(min_meeting_rooms([[7,10],[2,4]]))           # → 1


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given a list of intervals, find all the "gaps" (free time)
#    between them after merging overlapping ones.
#
# 2. Given two lists of intervals (for two people's busy times),
#    find all time slots where both are FREE. (LeetCode #986)
#
# MEDIUM:
# 3. Given an array of intervals where intervals[i] = [li, ri],
#    remove the minimum number of intervals so the rest don't
#    overlap. (LeetCode #435 — Non-overlapping Intervals)
#    Hint: greedy — sort by end time, keep the interval that ends earliest.
#
# 4. Given a list of intervals, for each interval return how many
#    OTHER intervals it overlaps with. (count overlaps per interval)
#
# HARDER:
# 5. Given employee schedules as lists of intervals, find their
#    common free time. (LeetCode #759)
#    Hint: flatten all intervals, sort, then find gaps.
#
