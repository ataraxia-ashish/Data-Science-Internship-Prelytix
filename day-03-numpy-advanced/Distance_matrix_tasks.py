import numpy as np

"""
Task 7: Distance matrix
Use points = np.array([1, 4, 9, 12, 20]).
(a) Build the 5 by 5 matrix whose entry [i, j] is |points[i] - points[j]|, with no loops.
(b) Check that the matrix is symmetric and that its diagonal is all zeros.
(c) For every point, find its nearest other point.
"""
points = np.array([1, 4, 9, 12, 20])

# (a) 5x5 distance matrix
dist = np.abs(points[:, np.newaxis] - points[np.newaxis, :])
print(dist)

# (b) check symmetric and zero diagonal
print("Symmetric:", np.array_equal(dist, dist.T))
print("Diagonal all zeros:", np.all(np.diag(dist) == 0))

# (c) nearest other point for every point
dist_copy = dist.astype(float)
np.fill_diagonal(dist_copy, np.inf)
nearest_idx = np.argmin(dist_copy, axis=1)
print("Nearest indices:", nearest_idx)
print("Nearest points:", points[nearest_idx])
