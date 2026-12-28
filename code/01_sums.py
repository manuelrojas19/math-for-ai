import math

x = [2, 4, 9]
print("sum          ", sum(x))
print("sum of sq.   ", sum(v * v for v in x))
print("square of sum", sum(x) ** 2)
print("product      ", math.prod(x))
print("mean         ", sum(x) / len(x))
