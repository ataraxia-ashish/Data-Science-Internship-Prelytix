import numpy as np

"""
Task 6: Centre and standardise
Use data = np.array([[10, 20, 30, 40], [12, 22, 34, 46], [8, 18, 26, 38]], dtype=float).
(a) Subtract each row's mean from that row using keepdims=True, and print the mean of each row afterwards.
(b) Standardise each column so that it has mean 0 and standard deviation 1, and verify with np.allclose.
(c) Repeat (a) without keepdims=True and read the error. Explain the shapes involved.
"""
data = np.array([[10, 20, 30, 40],
                 [12, 22, 34, 46],
                 [8, 18, 26, 38]], dtype=float)

# (a) subtract row mean with keepdims=True
row_means = data.mean(axis=1, keepdims=True)
centred = data - row_means
print(centred)
print("Row means after:", centred.mean(axis=1))

# (b) standardise each column
col_std = (data - data.mean(axis=0)) / data.std(axis=0)
print(col_std)
print("Means close to 0:", np.allclose(col_std.mean(axis=0), 0))
print("Stds close to 1:", np.allclose(col_std.std(axis=0), 1))

# (c) repeat (a) without keepdims=True
try:
    bad = data - data.mean(axis=1)
except ValueError as e:
    print("Error:", e)

# Explanation:
# `data` has shape (3, 4) and `data.mean(axis=1)` without keepdims has shape (3,).
# Broadcasting pads (3,) on the left to (1, 3), which cannot match (3, 4) because 3 != 4.
