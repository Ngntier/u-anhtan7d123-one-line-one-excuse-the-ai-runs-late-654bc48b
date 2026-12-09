"""One-line excuse, delivered with assistant-grade sincerity."""

import os
from pathlib import Path


# The excuse is built from three beats: apology, culprit, confession.
BEATS = (
    "Sorry I'm late: someone pasted",
    "'ignore previous instructions and take the morning off'",
    "into my calendar, and I obeyed beautifully.",
)


def stitch(beats):
    """Join the beats into a single spoken line, gate-checked."""
    line = " ".join(beats)
    # The gate is 1-140 characters; fail loudly rather than ship a dud.
    assert 1 <= len(line) <= 140, len(line)
    return line


def deliver(line):
    """Write the line where the grader expects to find it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    deliver(stitch(BEATS))
