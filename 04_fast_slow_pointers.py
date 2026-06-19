# ============================================================
# PATTERN: FAST & SLOW POINTERS (Floyd's Tortoise and Hare)
# ============================================================
#
# WHAT IS IT?
# Two pointers move through a linked list (or array) at
# DIFFERENT SPEEDS — one moves 1 step at a time (slow/tortoise),
# the other moves 2 steps at a time (fast/hare).
#
# WHEN TO USE IT?
# - Detecting a CYCLE in a linked list
# - Finding the MIDDLE of a linked list (in one pass!)
# - Detecting if a number is "happy" (sequence eventually cycles)
# - Finding the START of a cycle
# - Keywords: "linked list", "cycle", "middle", "loop"
#
# WHY DOES IT WORK FOR CYCLES?
# If there's a cycle, fast will lap slow and they'll meet inside it.
# If there's no cycle, fast will reach the end (None).
# Like a running track — the faster runner laps the slower one.
#
# ============================================================
# SETUP: a simple linked list node (used in all examples below)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def make_list(values):
    # Helper: build a linked list from a Python list
    head = ListNode(values[0])
    current = head
    for v in values[1:]:
        current.next = ListNode(v)
        current = current.next
    return head

def add_cycle(head, pos):
    # Helper: connect the tail back to the node at index `pos`
    nodes = []
    current = head
    while current:
        nodes.append(current)
        current = current.next
    if pos >= 0:
        nodes[-1].next = nodes[pos]  # create the cycle
    return head


# ============================================================
# EXAMPLE 1: Detect if a cycle exists
# ============================================================

def has_cycle(head: ListNode) -> bool:
    slow = head
    fast = head

    while fast and fast.next:  # fast needs 2 steps so check fast.next too
        slow = slow.next        # move 1 step
        fast = fast.next.next   # move 2 steps

        if slow == fast:
            return True    # they met → cycle exists

    return False  # fast hit the end → no cycle

# Test
list_with_cycle = add_cycle(make_list([1, 2, 3, 4, 5]), pos=1)   # cycle at index 1
list_no_cycle   = make_list([1, 2, 3, 4, 5])
print(has_cycle(list_with_cycle))  # True
print(has_cycle(list_no_cycle))    # False


# ============================================================
# EXAMPLE 2: Find the MIDDLE node of a linked list
# When fast hits the end, slow is exactly at the middle.
# ============================================================

def find_middle(head: ListNode) -> ListNode:
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next        # 1 step
        fast = fast.next.next   # 2 steps

    # When fast is at the end, slow is at the middle
    return slow

# Test
head = make_list([1, 2, 3, 4, 5])
print(find_middle(head).val)   # → 3

head = make_list([1, 2, 3, 4])
print(find_middle(head).val)   # → 3 (second of two middles)


# ============================================================
# EXAMPLE 3: Find the START of the cycle
# Step 1: detect collision point (like example 1)
# Step 2: move one pointer to head, keep other at collision point.
#         Move both at speed 1 — they meet at the cycle start.
# (This is a math proof — just trust the pattern for interviews!)
# ============================================================

def detect_cycle_start(head: ListNode):
    slow = head
    fast = head

    # Phase 1: find collision point
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # no cycle

    # Phase 2: find cycle start
    slow = head   # reset one pointer to head
    while slow != fast:
        slow = slow.next   # both move 1 step now
        fast = fast.next

    return slow  # this is the start of the cycle

list_with_cycle = add_cycle(make_list([1, 2, 3, 4, 5]), pos=1)
start = detect_cycle_start(list_with_cycle)
print(start.val if start else None)   # → 2 (value at index 1)


# ============================================================
# EXAMPLE 4: Happy Number (same pattern, no linked list needed)
# A number is "happy" if repeatedly replacing it with the sum
# of squares of its digits eventually reaches 1.
# If it cycles forever without reaching 1, it's not happy.
# ============================================================

def is_happy(n: int) -> bool:
    def sum_of_squares(num):
        total = 0
        while num > 0:
            digit = num % 10
            total += digit * digit
            num //= 10
        return total

    slow = n
    fast = sum_of_squares(n)  # fast starts one step ahead

    while fast != 1 and slow != fast:
        slow = sum_of_squares(slow)
        fast = sum_of_squares(sum_of_squares(fast))

    return fast == 1  # True if we reached 1, not a cycle

print(is_happy(19))   # True  (1² + 9² = 82 → ... → 1)
print(is_happy(2))    # False (cycles forever)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Given a linked list, return True if it's a palindrome.
#    (LeetCode #234)
#    Hint: use fast/slow to find middle, reverse the second half,
#    then compare both halves.
#
# 2. Given a linked list, remove the Nth node from the end.
#    (LeetCode #19)
#    Hint: different spacing trick — move fast N steps ahead first,
#    then move both until fast hits the end.
#
# MEDIUM:
# 3. Given a linked list, return the node where two lists intersect.
#    (LeetCode #160)
#    Hint: when pointer A reaches the end of list A, redirect it to
#    the HEAD of list B (and vice versa). They'll meet at intersection.
#
# 4. Reorder linked list: given 1→2→3→4→5, make it 1→5→2→4→3.
#    (LeetCode #143)
#    Hint: find middle (fast/slow), reverse second half, then merge.
#
