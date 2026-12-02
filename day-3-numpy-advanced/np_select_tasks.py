import numpy as np

"""
Task 3: np.select
Using the same scores, use np.select to give grades: A for 85 or more,
B for 70 or more, C for 55 or more, D for 40 or more, and F below 40.
Print the grades, count how many students got a B, and use
np.unique(grades, return_counts=True) to count every grade.
Experiment: list the conditions from the lowest to the highest. What goes wrong and why?
"""
scores = np.array([45, 82, 67, 55, 91, 38, 74])

conds = [scores >= 85, scores >= 70, scores >= 55, scores >= 40]
choices = ["A", "B", "C", "D"]
grades = np.select(conds, choices, default="F")
print(grades)

b_count = np.sum(grades == "B")
print("B count:", b_count)

unique_grades, counts = np.unique(grades, return_counts=True)
print(unique_grades)
print(counts)

# Experiment: lowest to highest conditions
bad_conds = [scores >= 40, scores >= 55, scores >= 70, scores >= 85]
bad_choices = ["D", "C", "B", "A"]
bad_grades = np.select(bad_conds, bad_choices, default="F")
print("Lowest to highest:", bad_grades)

# What goes wrong and why:
# np.select picks the FIRST matching condition in the list. Since scores >= 40 is checked first,
# every score of 40 or above (even 82 or 91) matches scores >= 40 and gets a "D".
