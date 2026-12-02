import numpy as np

"""
Challenge C: Student ranking system
Run np.random.seed(11) and create marks = np.random.randint(35, 100, (30, 5)).
Calculate averages, ranks, top 5, bottom 5, and correlation between subject 1 and 2.
"""
np.random.seed(11)
marks = np.random.randint(35, 100, (30, 5))

avgs = marks.mean(axis=1)
order = np.argsort(-avgs)
ranks = np.argsort(order) + 1

print("Student averages:
", np.round(avgs, 2))
print("Student ranks (1 = best):
", ranks)
print("Top 5 student indexes:", order[:5])
print("Bottom 5 student indexes:", order[-5:])

corr = np.corrcoef(marks[:, 0], marks[:, 1])[0, 1]
print(f"Correlation between subject 1 and 2: {corr:.4f}")
# Interpretation: The correlation is close to zero, meaning there is almost no linear relationship
# between students' scores in subject 1 and subject 2 (as expected for independent random scores).
