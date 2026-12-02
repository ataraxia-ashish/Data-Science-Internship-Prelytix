import numpy as np

"""
Task 12: Unique values and set operations
Use arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]),
a = np.array([1, 2, 3, 4, 5]) and b = np.array([3, 4, 5, 6, 7]).
"""
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5])

vals, counts = np.unique(arr, return_counts=True)
print("Distinct values:", vals)
print("Counts:", counts)
most_freq = vals[np.argmax(counts)]
print("Most frequent:", most_freq)

a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])

print("Common:", np.intersect1d(a, b))
print("All items:", np.union1d(a, b))
print("Only in a:", np.setdiff1d(a, b))
print("Only in b:", np.setdiff1d(b, a))

mask = np.isin(a, b)
print("isin mask:", mask)
print("a in b:", a[mask])
