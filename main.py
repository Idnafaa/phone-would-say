"""Emit the one thing this phone would say if it could talk.

make.fun's program harness collects a single text artifact from the
output directory. This module writes that artifact and nothing else:
no network, no input, just the phone's complaint about its owner.
"""

import os

# The phone has counted every unlock today and drawn its conclusion.
# The line is 94 characters, comfortably within the 1-to-200 gate.
COMPLAINT = (
    "You've unlocked me 147 times today and accomplished nothing "
    "\u2014 I'm a phone, not a slot machine."
)


def resolve_output_dir() -> str:
    """Honour the harness variables before falling back to /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def run() -> None:
    assert 1 <= len(COMPLAINT) <= 200, "complaint outside the gate"
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(COMPLAINT)


if __name__ == "__main__":
    run()
