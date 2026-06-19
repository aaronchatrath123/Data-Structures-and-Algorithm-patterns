# ============================================================
# PATTERN: HEAPS / PRIORITY QUEUES
# ============================================================
#
# WHAT IS IT?
# A heap is a data structure that always gives you the SMALLEST
# (min-heap) or LARGEST (max-heap) element in O(log n).
# Python's `heapq` is a MIN-HEAP by default.
#
# KEY OPERATIONS:
#   heapq.heappush(heap, item)   → add item, O(log n)
#   heapq.heappop(heap)          → remove & return SMALLEST, O(log n)
#   heap[0]                      → peek at SMALLEST without removing, O(1)
#
# MAX-HEAP TRICK IN PYTHON:
#   Python only has min-heap. To simulate max-heap, store NEGATED values.
#   Push -x instead of x. When you pop, negate again to get the real value.
#
# WHEN TO USE IT?
# - You need the K largest or K smallest elements
# - You need to repeatedly access the min or max efficiently
# - Scheduling/ordering problems (process with highest priority first)
# - Keywords: "top K", "K closest", "K most frequent", "median",
#   "task scheduler", "lazy deletion"
#
# MENTAL MODEL:
# A heap is like a waiting room where people sit in sorted order.
# The front of the room always has the person who should go next
# (smallest number = highest priority). Adding/removing is fast.
#
# ============================================================
# CLASSIC EXAMPLE 1: Top K Frequent Elements
# ============================================================
import heapq
from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    # Step 1: count frequencies
    count = Counter(nums)   # {value: frequency}

    # Step 2: use a MIN-heap of size k
    # We keep only the k most frequent elements in the heap.
    # When heap exceeds k, pop the LEAST frequent (min-heap → lowest freq pops)
    heap = []
    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))   # (frequency, value)
        if len(heap) > k:
            heapq.heappop(heap)   # remove the least frequent element

    return [num for freq, num in heap]

print(top_k_frequent([1,1,1,2,2,3], k=2))   # → [1, 2]


# ============================================================
# CLASSIC EXAMPLE 2: Kth Largest Element in an array
# ============================================================

def find_kth_largest(nums: list[int], k: int) -> int:
    # Keep a min-heap of size k.
    # The kth largest = the SMALLEST element of the k largest elements.
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)   # remove smaller ones, keep top-k largest
    return heap[0]   # the smallest of the top-k = kth largest

print(find_kth_largest([3,2,1,5,6,4], k=2))   # → 5


# ============================================================
# CLASSIC EXAMPLE 3: K Closest Points to Origin
# ============================================================

def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    heap = []
    for x, y in points:
        dist = x*x + y*y   # squared distance (no need for sqrt)
        # MAX-heap trick: store negative distance so closest points stay
        heapq.heappush(heap, (-dist, x, y))
        if len(heap) > k:
            heapq.heappop(heap)   # removes the FARTHEST point

    return [[x, y] for _, x, y in heap]

print(k_closest([[1,3],[-2,2],[5,8]], k=2))   # → [[-2,2],[1,3]]


# ============================================================
# CLASSIC EXAMPLE 4: Merge K Sorted Lists
# Push the FIRST element of each list into the heap.
# Always pop the smallest, advance that list's pointer, push next.
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_sorted_lists(lists: list[ListNode]) -> ListNode:
    heap = []

    # Initialize heap with the head of each list
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
            # (value, list_index, node) — list_index breaks ties so we don't compare nodes

    dummy = ListNode(0)
    current = dummy

    while heap:
        val, i, node = heapq.heappop(heap)   # get smallest across all lists
        current.next = node
        current = current.next

        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))  # push next from same list

    return dummy.next


# ============================================================
# CLASSIC EXAMPLE 5: TWO HEAPS — Find the Median from a data stream
# Big idea: split data into two halves:
#   max-heap (left half)  → gives you the largest of the small half
#   min-heap (right half) → gives you the smallest of the large half
# Median = average of both tops (even count) or top of larger heap (odd count)
# ============================================================

class MedianFinder:
    def __init__(self):
        self.small = []   # MAX-heap for the left (smaller) half (stored negated)
        self.large = []   # MIN-heap for the right (larger) half

    def add_num(self, num: int) -> None:
        # Always push to max-heap first
        heapq.heappush(self.small, -num)

        # Balance: largest of small must be <= smallest of large
        if self.small and self.large and (-self.small[0]) > self.large[0]:
            heapq.heappush(self.large, -heapq.heappop(self.small))

        # Balance sizes: small can be at most 1 larger than large
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        elif len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]   # odd total → middle is top of small
        return (-self.small[0] + self.large[0]) / 2.0

mf = MedianFinder()
mf.add_num(1)
mf.add_num(2)
print(mf.find_median())   # → 1.5
mf.add_num(3)
print(mf.find_median())   # → 2.0


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given a list of points, return the K nearest to the point (0,0).
#    (already shown above — now try doing it WITHOUT the max-heap trick:
#    just sort by distance. Then think about when the heap approach is better.)
#
# 2. Sort a nearly-sorted (k-sorted) array where each element is at
#    most k positions away from its sorted position.
#    Hint: maintain a min-heap of size k+1, popping the min each step.
#
# MEDIUM:
# 3. Given a string, rearrange it so no two adjacent characters are the same.
#    (LeetCode #767 — Reorganize String)
#    Hint: max-heap by frequency. Always place the most frequent char,
#    then the second-most frequent.
#
# 4. Task Scheduler: given tasks and a cooldown n, find the minimum
#    time to finish all tasks. (LeetCode #621)
#    Hint: always schedule the most frequent remaining task. Use a max-heap.
#
# 5. Connect Ropes: given rope lengths, connect them with minimum cost
#    (cost = sum of two rope lengths each time). (similar to LeetCode #1167)
#    Hint: always connect the two SHORTEST ropes. Min-heap is perfect.
#
# HARDER:
# 6. Sliding Window Median: find the median of each window of size k
#    as it slides over an array. (LeetCode #480)
#    Hint: two heaps + lazy deletion (mark deleted items, skip them on pop).
#
