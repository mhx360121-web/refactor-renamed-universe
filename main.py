#!/usr/bin/env python3
"""3 A.M. Refactor Commit Message entry.

The commit voice is cheerful, absolute, and faintly alarming. A
universe-wide rename is absurd, passing tests provide false comfort,
and notifying archaeologists implies the diff now needs excavation.
"""

import os

# One sentence in the voice of an agent committing at 3 a.m.
LINE = (
    "refactor: renamed the universe for consistency; tests pass, "
    "archaeologists have been notified."
)

# The commit-message gate allows 160 characters.
LIMIT = 160


def commit_message(text: str) -> str:
    """Strip the message while preserving its ominous confidence."""
    return text.strip()


def main() -> None:
    entry = commit_message(LINE)
    assert 0 < len(entry) <= LIMIT, f"commit message is {len(entry)} characters"
    assert "\n" not in entry, "the commit message must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as record:
        record.write(entry)


if __name__ == "__main__":
    main()
