import pytest
from app.priority import PriorityQueue

# Test that items are returned in priority order

def test_priority_order():
    pq = PriorityQueue()
    pq.add("low", 3)
    pq.add("medium", 2)
    pq.add("high", 1)
    assert pq.pop() == "high"
    assert pq.pop() == "medium"
    assert pq.pop() == "low"

# Test that adding duplicate priorities preserves insertion order

def test_duplicate_priorities():
    pq = PriorityQueue()
    pq.add("first", 1)
    pq.add("second", 1)
    assert pq.pop() == "first"
    assert pq.pop() == "second"

# Test that popping from empty queue raises IndexError

def test_empty_pop():
    pq = PriorityQueue()
    with pytest.raises(IndexError):
        pq.pop()

# Test that the queue can handle arbitrary comparable priorities

def test_comparable_priorities():
    pq = PriorityQueue()
    pq.add("a", 10)
    pq.add("b", 5)
    pq.add("c", 7)
    assert pq.pop() == "b"
    assert pq.pop() == "c"
    assert pq.pop() == "a"

# Test that the queue can be iterated over in priority order

def test_iteration():
    pq = PriorityQueue()
    pq.add("x", 2)
    pq.add("y", 1)
    pq.add("z", 3)
    items = list(pq)
    assert items == ["y", "x", "z"]
