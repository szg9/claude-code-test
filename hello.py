"""Egyszerű üdvözlő app.

Ha a user megad egy nevet, akkor "Hello <név>"-vel köszön,
ha nem ad meg semmit, akkor "Hello World"-öt ír ki.
A köszönés egy napszak-előtaggal kezdődik (Good morning / Good evening).
"""

from datetime import datetime


def _time_of_day_prefix(now: datetime) -> str:
    """Return the time-of-day prefix for ``now``.

    Mornings (before noon) get ``"Good morning"``; noon onward gets
    ``"Good evening"``.
    """
    return "Good morning" if now.hour < 12 else "Good evening"


def greet(name: str | None, now: datetime | None = None) -> str:
    """Return a time-of-day greeting for the given name.

    The greeting is prefixed with a time-of-day marker derived from
    ``now`` (e.g. ``"Good morning, Hello Gergo"``). ``now`` is injectable
    so callers and tests can control the clock; when omitted it defaults
    to the current local time.

    If ``name`` is empty, whitespace-only, or ``None``, the name part is
    ``"Hello World"``; otherwise it is ``"Hello <name>"`` with the
    surrounding whitespace stripped.
    """
    if now is None:
        now = datetime.now()
    prefix = _time_of_day_prefix(now)

    if name is None:
        return f"{prefix}, Hello World"
    name = name.strip()
    if not name:
        return f"{prefix}, Hello World"
    return f"{prefix}, Hello {name}"


def main() -> None:
    name = input("Mi a neved? ")
    print(greet(name))


if __name__ == "__main__":
    main()
