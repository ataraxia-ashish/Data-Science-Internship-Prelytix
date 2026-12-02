import os
import numpy as np

"""
Task 15: Marks dataset
Run np.random.seed(5) and create marks = np.random.randint(40, 100, (50, 4)).
Save to marks.csv, load back, find topper, subject averages, and students below 50.
"""
np.random.seed(5)
marks = np.random.randint(40, 100, (50, 4))

np.savetxt("marks.csv", marks, delimiter=",", fmt="%d", header="math,science,english,hindi", comments="")
loaded_marks = np.loadtxt("marks.csv", delimiter=",", skiprows=1, dtype=int)

totals = loaded_marks.sum(axis=1)
topper_row = np.argmax(totals)
print("Topper row:", topper_row)
print("Topper marks:", loaded_marks[topper_row])

subj_avg = loaded_marks.mean(axis=0)
print("Subject averages:", subj_avg)

below_50_count = np.sum(np.any(loaded_marks < 50, axis=1))
print("Students with < 50 in at least one subject:", below_50_count)

os.remove("marks.csv")
