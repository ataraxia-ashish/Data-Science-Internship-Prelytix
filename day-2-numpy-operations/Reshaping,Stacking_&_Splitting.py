import numpy as np
a = np.arange(24)

# Reshape : The number of elements must be same
b = a.reshape(4, 6)
c = a.reshape(2, 3, 4) # 3 Dimensional Array 
d = a.reshape(8, -1) # Auto computes rows/columns


# ravel vs flatten
flat_view = b.ravel() # View : Changes original variable too 
flat_copy = b.flatten() # Copy : Creates only copy

# Adding dimensions
x = np.array([1, 2, 3])
print(x[:, np.newaxis]) # shape (3,1) : column vector
print(x[np.newaxis, :]) # shape (1,3) : row vector

# Stacking 
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
np.vstack([a, b]) # shape (4,2)
np.hstack([a, b]) # shape (2,4)
np.concatenate([a,b], axis=0) # same as vstack
np.concatenate([a,b], axis=1) # same as hstack
np.stack([a, b], axis=0) # new axis → (2,2,2)


# Splitting
x = np.arange(12).reshape(4, 3)
parts = np.vsplit(x, 2) # split into 2 equal halves
np.hsplit(x, 3) # split into 3 column groups
