"""Simple greeting app.

If the user provides a name, it greets with "Hello <name>"; otherwise it
prints "Hello World". The greeting is prefixed with a time-of-day salutation
("Good morning" before noon, "Good evening" from noon onward).
"""

from datetime import datetime


def _time_of_day_prefix(now: datetime) -> str:
    """Return "Good morning" before noon, "Good evening" from noon onward."""
    return "Good morning" if now.hour < 12 else "Good evening"


def greet(name: str | None, now: datetime | None = None) -> str:
    """Return a time-prefixed greeting for the given name.

    If ``name`` is empty, whitespace-only, or ``None``, the greeting body is
    ``"Hello World"``; otherwise it is ``"Hello <name>"`` with the surrounding
    whitespace stripped. The result is prefixed with a time-of-day salutation,
    e.g. ``"Good morning, Hello Gergo"``.

    ``now`` lets callers inject the current time for deterministic testing; it
    defaults to the real clock (``datetime.now()``) when not supplied.
    """
    if now is None:
        now = datetime.now()

    if name is None:
        body = "Hello World"
    else:
        name = name.strip()
        body = f"Hello {name}" if name else "Hello World"

    return f"{_time_of_day_prefix(now)}, {body}"


def main() -> None:
    name = input("What is your name? ")
    print(greet(name))


if __name__ == "__main__":
    main()
