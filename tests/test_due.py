import datetime
import pytest

from app.due import overdue

# Helper to create a date

def d(y, m, d):
    return datetime.date(y, m, d)

@pytest.fixture
def tasks():
    return [
        {"title": "Task 1", "due": d(2023, 1, 1)},
        {"title": "Task 2", "due": d(2023, 12, 31)},
        {"title": "Task 3"},  # no due date
        {"title": "Task 4", "due": d(2022, 6, 15)},
    ]

def test_overdue_returns_only_titles(tasks):
    today = d(2023, 6, 1)
    result = overdue(tasks, today)
    assert result == ["Task 1", "Task 4"]

def test_overdue_skips_future_and_no_due(tasks):
    today = d(2023, 1, 1)
    result = overdue(tasks, today)
    assert result == ["Task 4"]

def test_overdue_empty_list():
    assert overdue([], datetime.date.today()) == []
