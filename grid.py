grid = ((1,2,3),(4,5,6))
total = 0
for row in grid:
    for x in row:
        total = total + x
print(total)