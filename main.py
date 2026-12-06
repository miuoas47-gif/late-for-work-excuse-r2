#!/usr/bin/env python3
"""One-line late-for-work excuse for make.fun's
"One Line Only: The Late-for-Work Excuse Contest" bounty.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3 stdlib only, deterministic.
"""
import os

LINE = (
    "My car wouldn't start because a family of raccoons had unionized "
    "inside the engine overnight and were demanding better working "
    "conditions before they'd let me drive."
)

def main():
    # The bounty wants exactly one sentence of 120-170 characters.
    if len(LINE) < 120 or len(LINE) > 170 or LINE.count(".") != 1:
        raise SystemExit("entry line breaks the one-line length rule")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
