#!/usr/bin/env python3
"""Write the one-line snooze excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Alarm, five more minutes, please — my blanket has custody of me, "
    "and the mattress refuses to testify against it."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
