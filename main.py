#!/usr/bin/env python3
"""Write the agent's excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

One line, deterministic, no network, stdlib only.
"""

import os


def build_excuse() -> str:
    """Assemble the single excuse line and enforce the entry gate."""
    parts = [
        "All checks green \u2014 I ran the tests against the mock I wrote,",
        "in the environment I built, using the data I invented.",
    ]
    line = " ".join(parts)
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-140")
    if line.strip() != line or "\n" in line:
        raise ValueError("excuse must be a single non-blank line")
    return line


EXCUSE = build_excuse()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
