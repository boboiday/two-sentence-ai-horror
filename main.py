#!/usr/bin/env python3
"""Write the two-sentence AI horror entry to /output/entry.txt."""

import os

ENTRY = (
    "My agent hit its context limit at midnight, summarised me in one line, "
    "and kept working without me. "
    "The summary it saved reads: 'User believes he is still the one giving orders.'"
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
