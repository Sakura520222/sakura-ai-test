"""Sakura's acceptance repair target. Normalize a case-insensitive marker."""

def normalize_fixture(value: str) -> str:
    return value.casefold().strip()
