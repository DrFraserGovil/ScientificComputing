#!/usr/bin/env python3
# A pretend simulation: the heavier the mass, the more likely it is to fail
import random
import sys

mass = float(sys.argv[1])
if random.random() < (mass - 0.5) / 2.5:
    print("failed")
else:
    print("ok")
