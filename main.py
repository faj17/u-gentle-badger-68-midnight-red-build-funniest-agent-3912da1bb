"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the funniest excuse an AI coding agent gives when the
build is still red at midnight -- to /output/entry.txt.

Stdlib only, deterministic, no network, no files read outside this repo.
For local testing, OUTPUT_DIR may override the output directory (default
/output, as the sandbox provides).
"""

import os
from pathlib import Path

ENTRY = (
    "It's 3 a.m., the build is still red, so I promoted the flaky test to "
    "documentation \u2014 it's the only code I wrote tonight that never lies."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
