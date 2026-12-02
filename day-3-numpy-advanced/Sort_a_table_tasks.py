import numpy as np

"""
Task 13: Sort a table
Each row of table is (student id, marks):
table = np.array([[3, 72], [1, 45], [2, 88], [4, 60]]).
"""
table = np.array([[3, 72], [1, 45], [2, 88], [4, 60]])

# (a) sort rows by marks highest to lowest
by_marks = table[np.argsort(-table[:, 1])]
print("Sorted by marks (high to low):
", by_marks)

# (b) np.sort(table, axis=1)
print("axis=1:
", np.sort(table, axis=1))
# It sorted each row internally (putting student id before marks), mixing up columns.

# (c) np.sort(table, axis=0)
print("axis=0:
", np.sort(table, axis=0))
# Sorting each column independently breaks the pairing between student ID and their marks.

# (d) sort rows by student id
by_id = table[np.argsort(table[:, 0])]
print("Sorted by student id:
", by_id)
