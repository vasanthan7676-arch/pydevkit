import string

import pytest

from pydevkit import generate_password


def test_length_and_categories():
    password = generate_password(24)
    assert len(password) == 24
    assert any(c in string.ascii_lowercase for c in password)
    assert any(c in string.ascii_uppercase for c in password)
    assert any(c in string.digits for c in password)
    assert any(c in string.punctuation for c in password)


def test_lowercase_only():
    password = generate_password(
        12, use_uppercase=False, use_digits=False, use_symbols=False
    )
    assert password.islower()
    assert password.isalpha()


def test_passwords_are_not_repeated():
    assert generate_password(16) != generate_password(16)


def test_too_short_raises():
    with pytest.raises(ValueError):
        generate_password(3)
