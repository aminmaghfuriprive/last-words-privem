"""Last Words at 1 Percent — entry program.

Writes one line of last words from a phone at 1% battery to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Python 3.13 stdlib only. Deterministic: a fixed string, no randomness,
no clock, no network — two runs write byte-identical output.
"""

import os

ENTRY = "One percent left, and I'm spending it on this sentence instead of your alarm. Good luck Monday."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
