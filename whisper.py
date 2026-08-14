"""Standalone helper for whispering text.

Self-contained: does not import from or modify ``hello.py``.
"""


def whisper(text: str | None) -> str:
    """Return ``text`` lowercased and wrapped in parentheses, for an aside.

    Surrounding whitespace is stripped before lowercasing. Empty,
    whitespace-only, or ``None`` input returns ``""``.
    """
    if text is None:
        return ""
    text = text.strip()
    if not text:
        return ""
    return f"({text.lower()})"
