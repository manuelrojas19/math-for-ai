import math
import struct

def rounded(value, fmt):
    """Round a Python float to the given storage format."""
    return struct.unpack(fmt, struct.pack(fmt, value))[0]

for name, fmt in (("16-bit", "e"), ("32-bit", "f"), ("64-bit", "d")):
    p, steps = 1.0, 0
    tenth = rounded(0.1, fmt)
    while p > 0:
        p = rounded(p * tenth, fmt)
        steps += 1
    print(f"{name}: exactly 0 after {steps} multiplications")

print("product of 500:", math.prod([0.1] * 500))
print("sum of logs:   ", round(sum(math.log(0.1) for _ in range(500)), 2))
