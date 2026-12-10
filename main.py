import os

line = "Your session has expired. Your 4,000-word draft is gone, please log in again to admire the empty box where it lived."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"
open(out, "w", encoding="utf-8").write(line)
