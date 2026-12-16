#!/usr/bin/env python3
"""The bed speaks for itself, in one line.

The joke lands on the blanket-as-support-group turn: specific,
bed-shaped, and impossible to swap into another prompt.
"""

import os

BED_LINE = (
    "I'm not holding you hostage, I'm holding you together: you got in "
    "at 2 a.m. crying about an email, so legally this blanket is a "
    "support group now, and support groups don't let members leave "
    "before the feeling passes."
)
CAP = 280


def deliver() -> None:
    """Write the line out, refusing anything past the house cap."""
    if len(BED_LINE) > CAP:
        raise ValueError(f"bed line is {len(BED_LINE)} chars, cap {CAP}")
    # Honour the harness folder when it names one.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(BED_LINE + "\n")


if __name__ == "__main__":
    deliver()
