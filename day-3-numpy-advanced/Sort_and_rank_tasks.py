import numpy as np

"""
Task 11: Sort and rank
Use names = np.array(["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"])
and scores = np.array([72, 45, 88, 60, 91, 55]).
"""
names = np.array(["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"])
scores = np.array([72, 45, 88, 60, 91, 55])

# (a) scores sorted ascending and original scores
print("Sorted:", np.sort(scores))
print("Original:", scores)

# (b) np.argsort(scores)
print("Argsort:", np.argsort(scores))

# (c) names from highest to lowest score
order = np.argsort(-scores)
print("Highest to lowest:", names[order])

# (d) names of top 3
print("Top 3:", names[order][:3])

# (e) rank of each student (1 = best)
ranks = np.argsort(order) + 1
print("Ranks:", ranks)

# (f) best and worst student using argmax and argmin
print("Best:", names[np.argmax(scores)])
print("Worst:", names[np.argmin(scores)])
