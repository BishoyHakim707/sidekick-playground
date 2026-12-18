"""Priority handling for tasks.

This module defines a simple :class:`Priority` enum and a :class:`Task`
class that stores a priority.  The :func:`sort_by_priority` helper
returns tasks sorted from highest to lowest priority.

The implementation is intentionally tiny – just enough to satisfy the
unit tests in ``tests/test_priority.py``.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
from typing import Iterable, List


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    name: str
    priority: Priority = Priority.MEDIUM


def sort_by_priority(tasks: Iterable[Task]) -> List[Task]:
    """Return *tasks* sorted from highest to lowest priority.

    The function accepts any iterable of :class:`Task` objects and
    returns a new list.  It is stable – tasks with the same priority
    keep their original order.
    """
    return sorted(tasks, key=lambda t: t.priority, reverse=True)


__all__ = ["Priority", "Task", "sort_by_priority"]
