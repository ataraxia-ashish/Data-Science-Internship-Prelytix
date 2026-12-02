import numpy as np

"""
Task 2: Vectorised if-else
Use scores = np.array([45, 82, 67, 55, 91, 38, 74]). Use np.where to:
(a) raise every score below 60 to 60,
(b) label each score "Dist" (80 or more), "Merit" (60 to 79) or "Pass" (below 60), using a nested np.where,
(c) give a 10 percent bonus to scores of 80 or more and leave the others unchanged.
Print (c) as decimals and again as whole numbers with .astype(int). What is the difference?
"""
scores = np.array([45, 82, 67, 55, 91, 38, 74])

# (a) raise every score below 60 to 60
raised = np.where(scores < 60, 60, scores)
print(raised)

# (b) label each score using nested np.where
labels = np.where(scores >= 80, "Dist", np.where(scores >= 60, "Merit", "Pass"))
print(labels)

# (c) 10 percent bonus to scores >= 80
bonus = np.where(scores >= 80, scores * 1.10, scores)
print(bonus)
print(bonus.astype(int))

# Difference: decimals keep the exact fractional bonus (e.g. 90.2, 100.1),
# while .astype(int) truncates (cuts off) the decimal part to whole numbers (90, 100).
