#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — entry program.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): an alarm clock's resignation letter to the owner who
keeps hitting snooze — grievance, handover, and last day, in the clock's
own dead-serious voice.

Deterministic, offline, no dependencies. Gate: 1-199 characters, UTF-8,
single non-blank line.
"""

import os
import sys

# The letter, assembled from named parts: the formal resignation, the
# grievance, the handover, and the last day.
OPENING = "I hereby resign, effective immediately:"
GRIEVANCE = "after 4,000 snoozes and two trips across the bedroom, I leave my post to the rooster next door."
LAST_DAY = "My last day was yesterday. You slept through it."


def build_entry() -> str:
    """Assemble the entry line from its parts."""
    return f"{OPENING} {GRIEVANCE} {LAST_DAY}"


def validate(entry: str) -> None:
    """Check the entry against the competition gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-199")
    # A real resignation needs a grievance and a last day or handover.
    if "resign" not in entry.lower():
        raise ValueError("entry must read as a resignation")
    if "last day" not in entry.lower():
        raise ValueError("entry must name a last day")
    # The grievance must be concrete: the snooze count and the handover.
    if "snoozes" not in entry.lower() or "rooster" not in entry.lower():
        raise ValueError("entry must carry its grievance and handover")
    entry.encode("utf-8")


def main() -> int:
    entry = build_entry()
    validate(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
