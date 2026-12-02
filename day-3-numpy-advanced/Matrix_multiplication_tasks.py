import numpy as np

"""
Task 8: Matrix multiplication
Use A = np.array([[1, 2], [3, 4]]) and B = np.array([[5, 6], [7, 8]]).
(a) Print A * B, A @ B and np.dot(A, B).
(b) Print the shape of np.ones((2, 3)) @ np.ones((3, 2)), then try np.ones((2, 3)) @ np.ones((2, 3)) and read the error.
(c) Calculate the dot product of [1, 2, 3] and [4, 5, 6].
"""
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# (a) element-wise vs matrix product
print(A * B)
print(A @ B)
print(np.dot(A, B))

# (b) shapes and inner dimension mismatch
print((np.ones((2, 3)) @ np.ones((3, 2))).shape)
try:
    bad = np.ones((2, 3)) @ np.ones((2, 3))
except ValueError as e:
    print("Error:", e)

# (c) dot product of two vectors
v = np.array([1, 2, 3])
w = np.array([4, 5, 6])
print(v @ w)
