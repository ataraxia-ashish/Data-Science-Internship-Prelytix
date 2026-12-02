import numpy as np

# 1D array
a = np.array([10, 20, 30, 40])
print(a)

# n dimensional array 
print(type(a)) 

# 2D array list of lists
m = np.array([[1, 2, 3],
 [4, 5, 6]])
print(m)


# Declaring data type
b = np.array([1, 2, 3], dtype=float)
c = np.array([1.5, 2.7], dtype=int)

# float64, int64
print(b.dtype, c.dtype) 