import numpy as np

"""
Task 5.5.1: Create two 3×3 random arrays A and B.
Compute element-wise product, division, and A raised to power B.
"""
a = np.random.rand(3, 3)
b = np.random.rand(3, 3)
print(a * b)
print(a / b)
print(a ** b)

"""
Task 5.5.2: Normalise an array of 10 random values
(make mean=0, std=1). Verify with .mean() and .std().
"""
values = np.random.randn(10)
norm = (values - values.mean()) / values.std()
print(norm)
print(norm.mean())
print(norm.std())

"""
Task 5.5.3: Given a 4×5 matrix of random integers 1–50,
find: overall sum, row-wise max, columnwise mean, and
the index of the global minimum.
"""
arr = np.random.randint(1, 51, size=(4, 5))
print(arr)
print(arr.sum())
print(arr.max(axis=1))
print(arr.mean(axis=0))
print(arr.argmin())

"""
Task 5.5.4: Use broadcasting to create the multiplication
table for numbers 1–9 as a 9×9 matrix. No loops allowed.
"""
nums = np.arange(1, 10)
table = nums[:, None] * nums[None, :]
print(table)

"""
Task 5.5.5: Apply np.sin and np.cos to 100 evenly spaced
angles from 0 to 2π. Verify that sin²(x) + cos²(x) ≈ 1
for all values.
"""
angles = np.linspace(0, 2 * np.pi, 100)
s = np.sin(angles)
c = np.cos(angles)
print(np.allclose(s**2 + c**2, 1))