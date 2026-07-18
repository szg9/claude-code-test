"""Egyszerű üdvözlő app.

Ha a user megad egy nevet, akkor "Hello <név>"-vel köszön,
ha nem ad meg semmit, akkor "Hello World"-öt ír ki.
"""


def greet(name: str | None) -> str:
    """Return a greeting for the given name.

    If ``name`` is empty, whitespace-only, or ``None``, returns
    ``"Hello World"``; otherwise returns ``"Hello <name>"`` with the
    surrounding whitespace stripped.
    """
    if name is None:
        return "Hello World"
    name = name.strip()
    if not name:
        return "Hello World"
    return f"Hello {name}"


def main() -> None:
    name = input("Mi a neved? ")
    print(greet(name))


if __name__ == "__main__":
    main()
