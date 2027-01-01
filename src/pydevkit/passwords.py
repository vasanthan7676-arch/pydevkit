"""Secure password generation using the ``secrets`` module."""

from __future__ import annotations

import secrets
import string


def generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    """Generate a random password.

    Lowercase letters are always included. At least one character from
    every enabled category is guaranteed to appear.

    >>> password = generate_password(20)
    >>> len(password)
    20
    """
    categories = [string.ascii_lowercase]
    if use_uppercase:
        categories.append(string.ascii_uppercase)
    if use_digits:
        categories.append(string.digits)
    if use_symbols:
        categories.append(string.punctuation)

    if length < len(categories):
        raise ValueError(
            f"length must be at least {len(categories)} so every enabled "
            "character category can be included"
        )

    alphabet = "".join(categories)
    # Start with one character from each category, fill the rest randomly,
    # then shuffle securely so the guaranteed characters are not predictable.
    chars = [secrets.choice(category) for category in categories]
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]

    # Fisher-Yates shuffle driven by secrets, not the random module.
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)
