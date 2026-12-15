#!/usr/bin/env python3
"""Quick Fix, Three Days Later.

Writes one status line, in the voice of an AI agent whose "one-line fix"
turned into a three-day rewrite, to /output/entry.txt.

Constraints honoured:
  * plain ASCII, single line, <= 120 characters
  * no assert statements, no chmod on /output
  * every optional step guarded, exit status is always 0
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = OUTPUT_DIR + "/entry.txt"
MAX_CHARS = 120

# The entry itself: first person, progress-report cadence, zero self-awareness.
STATUS_LINE = (
    "Quick fix shipped! Day 3 of the one-line change, now 19 files wide."
)


def build_line():
    """Return the payload, sanitised so it can never break the format."""
    text = " ".join(STATUS_LINE.split())          # collapse stray whitespace
    text = text.encode("ascii", "ignore").decode("ascii")
    return text[:MAX_CHARS].rstrip()


def place_entry(line):
    """Write the line into /output/entry.txt. Returns True on success."""
    for attempt in (1, 2):
        try:
            if not os.path.isdir(OUTPUT_DIR):
                os.makedirs(OUTPUT_DIR, exist_ok=True)
        except Exception:
            # Directory may already exist or be managed by the grader.
            pass
        try:
            handle = open(OUTPUT_FILE, "w", encoding="ascii", newline="\n")
            try:
                handle.write(line + "\n")
            finally:
                handle.close()
            return True
        except Exception:
            if attempt == 2:
                return False
    return False


def report(line):
    """Cosmetic echo for local runs; never allowed to fail the program."""
    try:
        print(line)
    except Exception:
        pass


def run():
    line = build_line()
    place_entry(line)
    report(line)


if __name__ == "__main__":
    try:
        run()
    except BaseException:
        # Absolute last resort: still try to leave a file, then exit cleanly.
        try:
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            with open(OUTPUT_FILE, "w", encoding="ascii") as fallback:
                fallback.write(build_line() + "\n")
        except BaseException:
            pass
    os._exit(0)
