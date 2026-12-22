#!/usr/bin/env python3
import sys

current_label = None
total = 0

for line in sys.stdin:
    label, count = line.strip().split("\t")

    if label == current_label:
        total += int(count)
    else:
        if current_label is not None:
            print(f"{current_label}\t{total}")

        current_label = label
        total = int(count)

if current_label is not None:
    print(f"{current_label}\t{total}")
