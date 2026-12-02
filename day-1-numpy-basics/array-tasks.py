import numpy as np 

"""
Task 2.3.1: Create a 1D array of 
integers from 5 to 50 in steps of 5.
Print its shape and dtype
"""
s = np.arange(5,55,5)
print(s)
print(s.shape)
print(s.dtype)
import numpy as np 

"""
Task 2.3.2: Create a 4×4 matrix of zeros and 
then set the diagonal elements to 1 
(without using np.eye).
Hint: use indexing with range().

"""
zero = np.zeros((4,4))
zero.flat[::5]=1
print(zero) 

"""
Task 2.3.3: Generate an array of 
20 evenly-spaced values between 0 and 2π (np.pi).
Compute sin of each value
"""
even = np.linspace(0,2*np.pi,20)
sin = np.sin(even)
print(sin)

"""
Task 2.3.4: Create a 3×3 random integer array 
with values between 10 and 99.
Find its minimum andmaximum values
"""
r = np.random.randint(10, 99, size=(3, 3))
print(r)
print(r.max())
print(r.min())

"""
Task 2.3.5: Build a 5×5 checkerboard pattern
 (alternating 0s and 1s) using slicing and zeros.
"""
checker = np.zeros((5,5),dtype=int)
print(checker)
checker[::2,::2]=1
checker[1::2,1::2]=1
print(checker)