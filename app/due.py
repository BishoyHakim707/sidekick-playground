import datetime

def overdue(tasks, today):
    """Return titles of tasks whose due date is before *today*.

    Parameters
    ----------
    tasks : list[dict]
        Each task is expected to have a ``title`` key and optionally a
        ``due`` key.  The ``due`` value must be a :class:`datetime.date`
        instance.  Tasks without a ``due`` key are ignored.
    today : datetime.date
        The reference date.

    Returns
    -------
    list[str]
        Titles of overdue tasks.
    """
    result = []
    for task in tasks:
        due = task.get("due")
        if due is None:
            continue
        if due < today:
            result.append(task["title"])
    return result
