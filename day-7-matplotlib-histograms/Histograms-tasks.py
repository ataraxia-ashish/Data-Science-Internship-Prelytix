import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

"""
Task 1: Generate 500 random ages between 0 and 80.
Plot a histogram with 10 bins. Add a black edge color to the bins.
"""
ages = np.random.randint(0, 81, size=500)
plt.hist(ages, bins=10, color="lightgreen", edgecolor="black")
plt.title("Random Ages Histogram")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

"""
Task 2: Create a pandas DataFrame of student marks and plot a histogram using pandas.
"""
df = pd.DataFrame({
    "Marks": [55, 62, 68, 70, 74, 78, 81, 85, 88, 92, 60, 73, 79, 84, 90]
})
df["Marks"].plot(kind="hist", bins=5, color="skyblue", edgecolor="black")
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.show()
