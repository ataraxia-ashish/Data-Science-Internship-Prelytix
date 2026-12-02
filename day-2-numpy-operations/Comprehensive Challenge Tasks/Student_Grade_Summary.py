import numpy as np

marks = np.array([
    [72, 85, 60, 78],
    [88, 92, 95, 90],
    [45, 52, 48, 55],
    [65, 70, 72, 68]
])

# a. total and average per student
totals = marks.sum(axis=1)
avgs = marks.mean(axis=1)
print(totals)
print(avgs)

# b. class average per subject
subj_avgs = marks.mean(axis=0)
print(subj_avgs)

# c. classify each student using np.where
status = np.where(avgs >= 80, "Distinction", np.where(avgs >= 65, "Merit", np.where(avgs >= 50, "Pass", "Fail")))
print(status)