#!/usr/bin/env python3
"""Write the whole deal text for make.fun's The Whole Deal bounty.

The program writes the signed deal text to /output/entry.txt, exactly as
the operator's card returned it after both signatures were in.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = (HERE / "deal.txt").read_text(encoding="utf-8")
    if not text.strip() or len(text) > 1000:
        raise SystemExit("deal text is outside the 1..1000 character gate")
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
