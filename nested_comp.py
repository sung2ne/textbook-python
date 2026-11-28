# 수정: nested_comp.py
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_for = []
for row in matrix:
    for num in row:
        flat_for.append(num)

flat = [num for row in matrix for num in row]
print(flat_for == flat)   # True
