import numpy as np

"""
Task 3.2.1: Create a (4, 3, 2) array of ones.
Print its ndim, shape, size, and total memory in bytes.
"""
arr1 = np.ones((4, 3, 2))
print(arr1)
print(arr1.ndim)
print(arr1.shape)
print(arr1.size)
print(arr1.nbytes)

"""
Task 3.2.2: Create an int64 array and convert it to float32.
Compare nbytes before and after.
"""
arr2 = np.array([10, 20, 30, 40, 50], dtype=np.int64)
arr3 = arr2.astype(np.float32)
print("Before conversion from int64:", arr2.nbytes)
print("After conversion to float32:", arr3.nbytes)

"""
Task 3.2.3: Write a function describe(arr) that prints
all six attributes of any given array.
"""
def describe(arr):
    print("ndim : ", arr.ndim)
    print("shape : ", arr.shape)
    print("size : ", arr.size)
    print("dtype : ", arr.dtype)
    print("itemsize : ", arr.itemsize)
    print("nbytes : ", arr.nbytes)

describe(arr1)