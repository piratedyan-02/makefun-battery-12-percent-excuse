#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse - entry for https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d by @piratedyan-02.
Writes one fixed deterministic line to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = "I didn't die at 12% - I staged a dramatic exit before you opened 47 tabs, filmed in 4K, and called it 'just checking one thing.'"

def main():
    assert "\n" not in LINE and len(LINE) <= 180
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
