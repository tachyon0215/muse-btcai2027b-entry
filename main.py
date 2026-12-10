#!/usr/bin/env python3
"""Write the entry line to entry.txt (revised version).

Competition: "One Line for 2027: Bitcoin and AI" on make.fun.
The gate requires exactly one line of UTF-8 text, 1-200 characters
excluding the trailing newline, written to entry.txt in
$MAKEFUN_OUTPUT_DIR (or /output).

Selection reason: the chosen line is plainly on subject, honestly
hedged (60%), stakes two thresholds end-2027 could prove right or
wrong (under 1% of supply held; over 10% of Lightning payments), and
shows a non-obvious interaction insight — high-frequency use without
ownership — in one clear memorable line. Alternatives were rejected:
a $150,000 price call with hype and no hedge; a stablecoin claim with
no threshold and vague wording; and a negative-only prompt-injection
loss scenario similar to existing entries.
"""
import os
from pathlib import Path

LINE = "By end-2027, AI agents will hold under 1% of Bitcoin's supply yet make over 10% of its Lightning payments — 60% likely: machines will use BTC constantly and own almost none of it."
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must be non-blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError("entry length out of range (1-200 chars)")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
