#!/usr/bin/env python3
"""Final Notice: Nine More Minutes — the one-line doomsday prediction."""

import os

LINE = "In 2052 humanity goes extinct, and the last sound on Earth is a Roomba bumping into the same wall it has already bumped into 40,000 times."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
