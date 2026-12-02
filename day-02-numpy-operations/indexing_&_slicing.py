import numpy as np
a = np.array([10, 20, 30, 40, 50, 60])

# First element 
print(a[0])

# Last element with negative indexing
print(a[-1])

# Slicing
print(a[1:4]) 
print(a[::2]) 

# Reversed
print(a[::-1]) 


# Modifying View vs Copy 

# View modification
s = a[2:5]
s[0] = 99
print(a) 

# Copy  modification
c = a[2:5].copy()
c[0] = 0
print(a) 


# 2-D Array Indexing
m = np.arange(1, 13).reshape(3, 4)

print(m[0, 2]) 
print(m[1, :]) 
print(m[:, 2]) 
print(m[0:2, 1:3]) 
print(m[-1, -1]) 


# Boolean Indexing

a = np.array([15, 42, -3, 87, -12, 55])

# Returns True or False
mask = a > 0
print(mask) 

# Prints result of masking
print(a[mask])

# Inline
print(a[a > 40]) # [42 87 55]

# np.where
print(np.where(a > 0, a, 0))
print(np.where(a > 50, 'High', 'Low'))