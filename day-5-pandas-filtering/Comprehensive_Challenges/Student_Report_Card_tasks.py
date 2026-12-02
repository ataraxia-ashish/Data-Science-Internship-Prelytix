import numpy as np
import pandas as pd

"""
7.1 Student Report Card
Create a 10-student DataFrame with Name, Math, Science, English, History.
(a) Add Total and Average columns.
(b) Add Grade: A(>=80), B(>=65), C(>=50), F(<50).
(c) Filter: students with Average > 70 AND no subject below 50.
(d) Sort by Average descending.
"""
df = pd.DataFrame({
    "Name": ["Aarav", "Riya", "Kabir", "Mira", "Om", "Diya", "Rohan", "Ananya", "Dev", "Sneha"],
    "Math": [85, 78, 92, 68, 45, 88, 62, 74, 95, 55],
    "Science": [80, 84, 89, 72, 52, 91, 58, 79, 48, 60],
    "English": [76, 88, 81, 79, 49, 85, 65, 82, 90, 64],
    "History": [82, 75, 87, 70, 50, 84, 60, 77, 88, 58]
})

subjects = ["Math", "Science", "English", "History"]

# (a) Add Total and Average columns
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# (b) Add Grade: A(>=80), B(>=65), C(>=50), F(<50)
conds = [df["Average"] >= 80, df["Average"] >= 65, df["Average"] >= 50]
choices = ["A", "B", "C"]
df["Grade"] = np.select(conds, choices, default="F")
print("Full Report Card:
", df)

# (c) Filter: students with Average > 70 AND no subject below 50
mask = (df["Average"] > 70) & (df[subjects] >= 50).all(axis=1)
passed = df[mask]
print("
Filtered (Average > 70 & all subjects >= 50):
", passed)

# (d) Sort by Average descending
sorted_df = df.sort_values(by="Average", ascending=False)
print("
Sorted by Average (descending):
", sorted_df)
