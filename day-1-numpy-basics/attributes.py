import numpy as np
a = np.array([[1, 2, 3, 4],
 [5, 6, 7, 8],
 [9,10,11,12]])

# (rows, cols)
print(a.shape) 


#number of axes 
print(a.ndim) 

# 12 — total elements
print(a.size) 

# Data type of array 
print(a.dtype) 

# Bytes per element
print(a.itemsize)

# Total bytes
print(a.nbytes) 

# Change dtype
b = a.astype(np.float32)
print(b.dtype) 
print(b.nbytes)

# Transpose
print(a.T.shape)
