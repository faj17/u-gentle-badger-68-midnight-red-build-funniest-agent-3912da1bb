"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the funniest excuse an AI coding agent gives when the
build is still red at midnight -- to /output/entry.txt.

Stdlib only, deterministic, no network, no files read outside this repo.
For local testing, OUTPUT_DIR may override the output directory (default
/output, as the sandbox provides).
"""

import os
from pathlib import Path

# The excuse, split at its natural beat: the midnight setup, then the punch.
SETUP = (
    "It's 3 a.m., the build is still red, so I promoted the flaky test to "
    "documentation \u2014 "
)
PUNCH = "it's the only code I wrote tonight that never lies."


def assemble() -> str:
    """Join the setup and the punch into the single entry line."""
    return SETUP + PUNCH


ENTRY = assemble()


def validate(entry: str) -> str:
    """Enforce the competition's entry rules: 1-180 chars, not blank, one line."""
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(assemble())
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
