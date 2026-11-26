"""Rejected Olympic Sports - make.fun entry.

Writes one funny single-line sport the Olympics turned down to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, 81 characters. The gate (RULES.txt) allows 1-200.
LINE = "Competitive hide-and-seek: the gold went to a man the judges still haven't found."

# Enforce the gate locally: a line outside 1-200 characters is refused.
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
