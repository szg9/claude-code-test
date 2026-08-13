"""Egyszerű üdvözlő app.

Ha a user megad egy nevet, akkor "Hello <név>"-vel köszön,
ha nem ad meg semmit, akkor "Hello World"-öt ír ki.
"""


def _resolve_name(name: str | None) -> str:
    """Return the stripped name, or ``"World"`` when it is missing or blank.

    ``name`` counts as missing if it is ``None``, empty, or whitespace-only.
    """
    if name is None:
        return "World"
    return name.strip() or "World"


def greet(name: str | None) -> str:
    """Return a greeting for the given name.

    If ``name`` is empty, whitespace-only, or ``None``, returns
    ``"Hello World"``; otherwise returns ``"Hello <name>"`` with the
    surrounding whitespace stripped.
    """
    return f"Hello {_resolve_name(name)}"


def farewell(name: str | None) -> str:
    """Return a farewell for the given name.

    If ``name`` is empty, whitespace-only, or ``None``, returns
    ``"Goodbye World"``; otherwise returns ``"Goodbye <name>"`` with the
    surrounding whitespace stripped.
    """
    return f"Goodbye {_resolve_name(name)}"


def main() -> None:
    name = input("Mi a neved? ")
    print(greet(name))


if __name__ == "__main__":
    main()
