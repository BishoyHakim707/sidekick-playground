"""Tests for :mod:`app.priority`.

The tests exercise the :class:`Priority` enum and the :func:`compare`
function.
"""

import pytest

from app.priority import Priority, compare


def test_priority_values():
    assert Priority.LOW == 1
    assert Priority.MEDIUM == 2
    assert Priority.HIGH == 3


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (Priority.LOW, Priority.MEDIUM, -1),
        (Priority.MEDIUM, Priority.LOW, 1),
        (Priority.HIGH, Priority.HIGH, 0),
    ],
)
def test_compare(a, b, expected):
    assert compare(a, b) == expected


# End of file
