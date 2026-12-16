#!/usr/bin/env python3
# A pretend simulation, run many times for a single mass
import random
import sys

mass = float(sys.argv[1])
repeats = int(sys.argv[2])
batch = int(sys.argv[3])

for run in range(repeats):
    # Python starts counting at 0 (not 1), and each batch already completed gives an offset
    total_run = 1 + run + repeats * (batch-1)
    if random.random() < (mass - 0.5) / 2.5:
        print(f"{total_run},{mass},failed")
    else:
        print(f"{total_run},{mass},ok")
