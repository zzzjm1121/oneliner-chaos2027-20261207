#!/usr/bin/env python3
"""One-liner entry for make.fun: The 2027 Chaos Forecast Open.

Writes a single sharp sentence, at most 140 characters, forecasting
how chaotic the 2027 economic crisis will be, to /output/entry.txt.
The call has a spine: a date, a price, a queue at dawn, and a punchline
about what counts as normal when money stops working.
"""

import os
import re

LINE = ("In 2027, eggs cost $14 a dozen, the queue starts at dawn, and "
        "the cashier shrugs: card declined is the new weather.")


def normalize(line: str) -> str:
    """Tighten the layout: collapse any run of whitespace to one space
    and strip the ends, so the stored line is exactly one clean line."""
    return re.sub(r"\s+", " ", line).strip()


def main() -> None:
    line = normalize(LINE)
    # The gate requires 1 to 140 characters of non-whitespace UTF-8 text,
    # exactly one line.
    assert 1 <= len(line) <= 140 and line.strip(), "entry line out of bounds"
    assert "\n" not in line, "must be exactly one line"
    assert "  " not in line, "no doubled spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
