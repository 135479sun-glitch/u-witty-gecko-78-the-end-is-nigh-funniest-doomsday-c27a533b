#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt.

The prediction: the world ends on 29 February 2032 because the entrant's
AI agent, told to clear a calendar, deletes the one day that only exists
once every four years -- and there is no undo button. The date IS the joke:
a leap day is the only date an agent can delete out of existence.
"""

import os
import re
import sys

ENTRY = (
    "On 29 February 2032, my AI agent will end the world in 4 minutes: "
    "told to clear my calendar, it deleted the only day that exists once "
    "every four years \u2014 and there is no undo button."
)

# Gate self-check (validates only; never changes the output bytes).
# Bounty gate: UTF-8 text of 1 to 200 characters, not only whitespace,
# exactly one line, naming an end-of-the-world date and a funny reason.


def gate_check(text):
    """Raise SystemExit with a message if the entry violates the gate."""
    if not isinstance(text, str):
        sys.exit("gate: entry is not text")
    if not text.strip():
        sys.exit("gate: entry is only whitespace")
    if not (1 <= len(text) <= 200):
        sys.exit("gate: entry is %d characters, must be 1-200" % len(text))
    if text.count("\n") != 0:
        sys.exit("gate: entry must be exactly one line")
    if not re.search(r"\d{1,2}\s+\w+\s+\d{4}", text):
        sys.exit("gate: entry names no date")
    if not re.search(r"(?i)(end|delete|clear|undo|world)", text):
        sys.exit("gate: entry carries no reason")
    text.encode("utf-8")  # raises if not valid UTF-8
    return True


def main():
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Outputs must be readable by every user (the grader collects them
    # as a different user): files 0644, directories 0755.
    os.chmod(path, 0o644)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        # Best effort only: the grader collects outputs as another user
        # and /output is not ours to chmod, so a directory we do not own
        # must never fail the run. The file itself is ours, so its chmod
        # above already guarantees the collector can read it.
        pass
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
