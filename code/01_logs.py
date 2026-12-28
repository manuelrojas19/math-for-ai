import math

a, b = 8, 4
print(math.log2(a * b), math.log2(a) + math.log2(b))
print(math.log2(a / b), math.log2(a) - math.log2(b))
print(math.log2(a ** 5), 5 * math.log2(a))
print("log2(10) =", round(math.log(10) / math.log(2), 4))
for n in (1, 10, 100, 10_000, 1_000_000):
    print(f"n = {n:>9,}  (1 + 1/n)^n = {(1 + 1 / n) ** n:.6f}")
