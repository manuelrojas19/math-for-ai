total = 0
for i in range(1, 3):        # outer sum: i = 1, 2
    row = 0
    for j in range(1, 4):    # inner sum: j = 1, 2, 3
        row += i * j
    print(f"i = {i}: row sum = {row}")
    total += row
print("total =", total)
