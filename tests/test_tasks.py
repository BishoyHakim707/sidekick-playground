import pytest

from app.tasks import TaskList


def test_add_and_complete():
    tl = TaskList()
    a = tl.add("Write report")
    b = tl.add("Fix login")
    tl.complete(a.id)
    assert [t.title for t in tl.open_tasks()] == ["Fix login"]
    assert b.done is False


def test_empty_title_is_refused():
    with pytest.raises(ValueError):
        TaskList().add("   ")


def test_unknown_task():
    with pytest.raises(KeyError):
        TaskList().complete(999)
