import numpy as np

"""
Task 4: Fancy indexing
Use m = np.arange(25).reshape(5, 5). Print:
(a) rows 0, 2 and 4,
(b) the items at (0, 4), (1, 3) and (2, 2),
(c) the 3 by 3 sub-matrix of rows [1, 3, 4] and columns [0, 2, 4] using np.ix_,
(d) the first row of the row-flipped matrix and of the column-flipped matrix,
(e) the main diagonal two ways: with fancy indexing (m[np.arange(5), np.arange(5)]) and with np.diag.
"""
m = np.arange(25).reshape(5, 5)
print(m)

# (a) rows 0, 2 and 4
print(m[[0, 2, 4], :])

# (b) items at (0, 4), (1, 3) and (2, 2)
print(m[[0, 1, 2], [4, 3, 2]])

# (c) 3x3 sub-matrix using np.ix_
print(m[np.ix_([1, 3, 4], [0, 2, 4])])

# (d) first row of row-flipped and column-flipped matrix
print(m[::-1, :][0])
print(m[:, ::-1][0])

# (e) main diagonal two ways
print(m[np.arange(5), np.arange(5)])
print(np.diag(m))
