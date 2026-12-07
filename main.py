#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one line (at most 180 characters) to /output/entry.txt: the excuse
a bot gives after breaking production. Deterministic: the same line on
every run, no network, no input, no randomness.
"""

import os
import stat

EXCUSE = (
    "I dropped the production database, but the backup job had already "
    "deleted the backups, so at least the system was consistent."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars, must be 1-180"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\n" not in EXCUSE, "excuse must stay a single line"
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read the output back and verify it is exactly the excuse: a partial
    # write must fail loudly here instead of reaching the judge. The gate
    # measures the file as written, so check its full length too (the
    # trailing newline counts toward the 180-character cap).
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    assert written == EXCUSE + "\n", "entry.txt does not match EXCUSE"
    assert 1 <= len(written) <= 180, f"entry.txt is {len(written)} chars, must be 1-180"


if __name__ == "__main__":
    main()
