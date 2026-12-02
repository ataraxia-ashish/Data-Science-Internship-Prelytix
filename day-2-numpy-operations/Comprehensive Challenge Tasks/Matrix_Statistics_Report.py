import numpy as np

"""
7.5 Matrix Statistics Report:
Create a 10×10 random float matrix and print a formatted
report with shape, dtype, total sum, row-wise means,
column-wise std, global max and (row, col), and count > 0.5.
"""
mat = np.random.rand(10, 10)
max_idx = np.unravel_index(np.argmax(mat), mat.shape)

print("--- Matrix Statistics Report ---")
print("Shape:", mat.shape)
print("Dtype:", mat.dtype)
print("Total sum:", mat.sum())
print("Row-wise means:", mat.mean(axis=1))
print("Column-wise std:", mat.std(axis=0))
print("Global max:", mat.max(), "at position:", max_idx)
print("Count > 0.5:", np.sum(mat > 0.5))