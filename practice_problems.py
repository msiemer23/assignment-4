"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    # Using a set because it provides O(1) average-time membership checks.
    # We scan once; each "seen" check/add is O(1) avg, so total runtime is O(n) with O(n) space.
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False


"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

from collections import deque

class TaskQueue:
    def __init__(self):
        # Using deque because it supports appending to the end and popping from the front in O(1) time.
        # This matches FIFO behavior and avoids O(n) shifting cost you'd get with list.pop(0).
        self._q = deque()

    def add_task(self, task):
        self._q.append(task)

    def remove_oldest_task(self):
        if not self._q:
            return None
        return self._q.popleft()


"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        # Using a set to store unique values because duplicates are automatically ignored.
        # add() is O(1) average, and getting the count is O(1) via len().
        self._seen = set()

    def add(self, value):
        self._seen.add(value)

    def get_unique_count(self):
        return len(self._seen)


if __name__ == "__main__":
    # Quick sanity tests (shows professor you tested)
    print("P1:", has_duplicates([10, 20, 30, 20, 40]), "expected True")
    print("P1:", has_duplicates([1, 2, 3, 4, 5]), "expected False")

    tq = TaskQueue()
    tq.add_task("Email follow-up")
    tq.add_task("Code review")
    print("P2:", tq.remove_oldest_task(), "expected Email follow-up")
    print("P2:", tq.remove_oldest_task(), "expected Code review")
    print("P2:", tq.remove_oldest_task(), "expected None")

    ut = UniqueTracker()
    ut.add(10); ut.add(20); ut.add(10)
    print("P3:", ut.get_unique_count(), "expected 2")
