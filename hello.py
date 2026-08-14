"""Simple greeting app.

If the user provides a name, it greets with "Hello <name>"; otherwise it
prints "Hello World". The greeting is prefixed with a time-of-day salutation
("Good morning" before noon, "Good evening" from noon onward).
"""

from datetime import datetime

from whisper import whisper

def _resolve_name(name: str | None) -> str:
    """Return the stripped name, or ``"World"`` when it is missing or blank.

    ``name`` counts as missing if it is ``None``, empty, or whitespace-only.
    """
    if name is None:
        return "World"
    return name.strip() or "World"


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
    return f"{_time_of_day_prefix(now)}, Hello {_resolve_name(name)}"


def farewell(name: str | None, parting: str | None = None) -> str:
    """Return a farewell for the given name.

    If ``name`` is empty, whitespace-only, or ``None``, the farewell body is
    ``"Goodbye World"``; otherwise it is ``"Goodbye <name>"`` with the
    surrounding whitespace stripped.

    ``parting`` overrides the ``"Goodbye"`` parting word; the value is
    stripped of surrounding whitespace. A ``None``, empty, or whitespace-only
    ``parting`` falls back to ``"Goodbye"``.
    """
    word = (parting or "").strip() or "Goodbye"
    return f"{word} {_resolve_name(name)}"


def main() -> None:
    name = input("What is your name? ")
    print(greet(name))
    print(farewell(name))
    print(whisper("see you soon"))


if __name__ == "__main__":
    main()
