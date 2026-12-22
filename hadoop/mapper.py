#!/usr/bin/env python3
import sys

for line in sys.stdin:
    fields = line.rstrip("\n").split("\t", 2)

    if fields and fields[0] in ("0", "1"):
        print(f"{fields[0]}\t1")
