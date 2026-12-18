# Add up the first hundred million terms of 1/1 + 1/2 + 1/3 + ...
n = 100_000_000
total = 0.0
for i in range(1, n + 1):
    total += 1.0 / i
print(f"Sum from 1/1 to 1/{n} = {total:.6g}")
