"""Emit the battery's one-line verdict to the make.fun output folder."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_entry() -> str:
    raw = (HERE / "entry.txt").read_text(encoding="utf-8")
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must hold exactly one line, found {len(lines)}")
    return lines[0]


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = read_entry()
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        print("verification failed: output does not match entry.txt", file=sys.stderr)
        return 1
    print(written, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
