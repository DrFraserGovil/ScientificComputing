# The same sum as race.py, but numpy does the loop (in compiled code)
import numpy as np

n = 100_000_000
terms = np.arange(1, n + 1, dtype=float)  # 1, 2, 3, ..., n
np.reciprocal(terms, out=terms)           # 1/1, 1/2, 1/3, ..., 1/n
print(f"Sum from 1/1 to 1/{n} = {terms.sum():.6g}")
