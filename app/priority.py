"""Priority module.

Defines a simple :class:`Priority` enum and a helper :func:`compare`.
"""

from __future__ import annotations

from enum import IntEnum


class Priority(IntEnum):
    """Simple priority levels.

    The integer value represents the relative importance – higher numbers
    mean higher priority.
    """

    LOW = 1
    MEDIUM = 2
    HIGH = 3


def compare(a: Priority, b: Priority) -> int:
    """Return negative if *a* < *b*, zero if equal, positive if *a* > *b*.

    Parameters
    ----------
    a, b: :class:`Priority`
        Priorities to compare.
    """
    return int(a) - int(b)


# End of file
