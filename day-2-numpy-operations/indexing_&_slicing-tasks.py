import numpy as np

"""
Task 4.4.1: Given arr = np.arange(1, 26).reshape(5, 5),
extract the 3×3 sub-matrix from the centre.
"""
arr = np.arange(1, 26).reshape(5, 5)
print(arr)
centre = arr[1:4, 1:4]
print(centre)

"""
Task 4.4.2: Reverse every row of a 4×4 random integer
matrix using slicing.
"""
arr2 = np.random.randint(1, 50, size=(4, 4))
print(arr2)
rev = arr2[:, ::-1]
print(rev)

"""
Task 4.4.3: From the array [34, -5, 12, 0, -8, 99, 47, -1],
extract all negative values and replace them with their
absolute values in the original array.
"""
nums = np.array([34, -5, 12, 0, -8, 99, 47, -1])
neg = nums[nums < 0]
print(neg)
nums[nums < 0] = np.abs(nums[nums < 0])
print(nums)

"""
Task 4.4.4: Create a 6×6 identity-like matrix using np.eye,
then set all values in rows 2–4 and columns 2–4 to 5.
"""
eye_mat = np.eye(6)
eye_mat[1:4, 1:4] = 5
print(eye_mat)

"""
Task 4.4.5: Use np.where to classify an array of 10 random
scores (0–100): 'A' if >= 80, 'B' if >= 60, else 'C'.
"""
scores = np.random.randint(0, 101, size=10)
print(scores)
grades = np.where(scores >= 80, 'A', np.where(scores >= 60, 'B', 'C'))
print(grades)