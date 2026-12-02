import numpy as np

"""
Task 6.3.1: Create a 1D array of 30 elements and reshape it
into (5, 6), (2, 3, 5), and (6, 5). Confirm all have 30 elements.
"""
arr = np.arange(30)
r1 = arr.reshape(5, 6)
r2 = arr.reshape(2, 3, 5)
r3 = arr.reshape(6, 5)
print(r1.size, r2.size, r3.size)

"""
Task 6.3.2: Stack two 3×4 arrays vertically and horizontally.
Print the shape of each result.
"""
a = np.ones((3, 4), dtype=int)
b = np.zeros((3, 4), dtype=int)
v_stack = np.vstack((a, b))
h_stack = np.hstack((a, b))
print(v_stack.shape)
print(h_stack.shape)

"""
Task 6.3.3: Create a column vector from [10, 20, 30, 40]
using np.newaxis. Add it to a 4×3 matrix using broadcasting.
"""
col = np.array([10, 20, 30, 40])[:, np.newaxis]
mat = np.ones((4, 3), dtype=int)
res = mat + col
print(res)

"""
Task 6.3.4: Create a 6×4 array, split it into 3 equal pieces
along the row axis, and print each piece.
"""
grid = np.arange(24).reshape(6, 4)
parts = np.split(grid, 3, axis=0)
for p in parts:
    print(p)