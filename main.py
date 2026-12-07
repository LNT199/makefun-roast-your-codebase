#!/usr/bin/env python3
"""One-line roast of a codebase, for make.fun."""

import os

ENTRY = "Python's pickle baked do_stuff_final_v2_REAL into 7 years of SEC archives, so when my refactor broke restores, our compliance officer reported me for destroying evidence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
