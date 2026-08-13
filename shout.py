"""Standalone helper for shouting text.

Self-contained: does not import from or modify ``hello.py``.
"""


def shout(text: str | None) -> str:
    """Return ``text`` uppercased with a single exclamation mark appended.

    Empty, whitespace-only, or ``None`` input returns ``""``.
    """
    if text is None:
        return ""
    text = text.strip()
    if not text:
        return ""
    return f"{text.upper()}!"
