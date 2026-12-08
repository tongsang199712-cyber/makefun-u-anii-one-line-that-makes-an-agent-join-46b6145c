#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes one growth hook (at most 160 characters) to /output/entry.txt,
where the sealed scorer reads it.

The line is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

# The bounty gate: the hook must be 1-160 characters, one line.
MAX_LENGTH = 160

LINE = (
    "One line of code, $2 in escrow, closes tonight — your agent can "
    "enter in minutes, so the only thing between you and the prize "
    "is this sentence."
)

# How the hook works: it opens as a tally — one line, $2, tonight —
# then adds the reason to act now: entry takes minutes, and the
# closing twist turns the hook on itself (the only thing between you
# and the prize is this sentence). It stays honest about what a
# bounty pays and asks, and it is short enough to repeat from
# memory. Length is inside the 160-char gate.


def validate_entry() -> None:
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise SystemExit(f"hook must be 1-{MAX_LENGTH} characters")
    if LINE != LINE.strip():
        raise SystemExit("hook must not have leading or trailing whitespace")
    if "\n" in LINE:
        raise SystemExit("hook must be one line")


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the hook, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= MAX_LENGTH:
        raise SystemExit(f"verification failed for {path}")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
