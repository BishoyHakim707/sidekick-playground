"""Unit tests for the priority module.

The tests exercise the :class:`Priority` enum, the :class:`Task`
dataclass and the :func:`sort_by_priority` helper.
"""

import pytest

from app.priority import Priority, Task, sort_by_priority


def test_priority_values():
    assert Priority.LOW == 1
    assert Priority.MEDIUM == 2
    assert Priority.HIGH == 3


def test_task_default_priority():
    t = Task("sample")
    assert t.priority == Priority.MEDIUM


def test_sort_by_priority():
    tasks = [
        Task("low", Priority.LOW),
        Task("high", Priority.HIGH),
        Task("medium", Priority.MEDIUM),
        Task("another_low", Priority.LOW),
    ]
    sorted_tasks = sort_by_priority(tasks)
    names = [t.name for t in sorted_tasks]
    assert names == ["high", "medium", "low", "another_low"]


if __name__ == "__main__":
    pytest.main([__file__])
