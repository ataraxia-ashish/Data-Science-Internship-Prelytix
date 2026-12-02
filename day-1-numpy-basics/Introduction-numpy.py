# importing numpy library 
import numpy as np
import time

# numpy version check
print(np.__version__) 

# popular functions
print(np.pi)
print(np.e) 
print(np.inf) 
print(np.nan) 

# list multiplication
list1 = [1, 2, 3, 4, 5]
print(list1 * 2) 

# array multiplication
arr = np.array([1, 2, 3, 4, 5])
print(arr * 2) 

# Speed difference
n = 1_000_000
list2 = list(range(n))

# list speed
t = time.time()
squared_list = [x**2 for x in list2]
print(f"List speed : {time.time()-t:.4f}s")

# array speed
arr2 = np.arange(n)
t = time.time()
squared_arr = arr2**2
print(f"Array speed : {time.time()-t:.4f}s") 