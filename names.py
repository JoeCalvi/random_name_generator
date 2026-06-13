"""Name generation logic."""

import random

FIRST_NAMES = [
    "Alex", "Jordan", "Taylor", "Morgan", "Casey",
    "Riley", "Quinn", "Avery", "Blake", "Cameron",
    "Dakota", "Emery", "Finley", "Harper", "Jamie",
    "Kai", "Logan", "Noah", "Parker", "Reese",
    "Sam", "Skyler", "Sydney", "Charlie", "Drew",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
    "Wilson", "Anderson", "Thomas", "Taylor", "Moore",
    "Jackson", "Martin", "Lee", "Thompson", "White",
    "Harris", "Clark", "Lewis", "Walker", "Hall",
]


def generate_name() -> str:
    """Return a random full name."""
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def generate_names(count: int) -> list[str]:
    """Return a list of random full names."""
    return [generate_name() for _ in range(count)]
