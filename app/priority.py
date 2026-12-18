"""Simple priority queue implementation.

The queue stores items with an associated priority. Lower numeric values
represent higher priority. Items with the same priority are returned in the
order they were added.
"""

import heapq
from collections import deque

class PriorityQueue:
    """A priority queue that returns items in ascending priority order.

    Items with the same priority are returned in FIFO order.
    """

    def __init__(self):
        self._heap = []  # list of tuples (priority, count, item)
        self._counter = 0  # ensures FIFO for equal priorities

    def add(self, item, priority):
        """Add *item* with the given *priority*.

        Args:
            item: The object to store.
            priority: A comparable value; lower values mean higher priority.
        """
        heapq.heappush(self._heap, (priority, self._counter, item))
        self._counter += 1

    def pop(self):
        """Remove and return the highest priority item.

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._heap:
            raise IndexError("pop from empty PriorityQueue")
        return heapq.heappop(self._heap)[2]

    def __iter__(self):
        """Iterate over items in priority order without modifying the queue."""
        # Create a copy of the heap to avoid mutating the original
        temp = list(self._heap)
        heapq.heapify(temp)
        while temp:
            yield heapq.heappop(temp)[2]
