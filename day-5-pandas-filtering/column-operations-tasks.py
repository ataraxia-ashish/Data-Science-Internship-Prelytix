import numpy as np
import pandas as pd
import seaborn as sns

"""
Task 1: On Titanic: add FamilySize, IsAlone (1/0), and AgeGroup
('Child'/<18, 'Adult'/18-60, 'Senior'>60).
"""
df = sns.load_dataset("titanic")

df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(
    df["age"] < 18,
    "Child",
    np.where(df["age"] <= 60, "Adult", "Senior")
)
print(df[["sibsp", "parch", "FamilySize", "IsAlone", "age", "AgeGroup"]].head(10))

"""
Task 2: Rename all Titanic columns to TitleCase.
Then reset them back to lowercase using a single rename call.
"""
df = df.rename(columns=str.title)
print("TitleCase columns:\n", list(df.columns))

df = df.rename(columns=str.lower)
print("Lowercase columns:\n", list(df.columns))

"""
Task 3: Convert the 'fare' column from float64 to int.
What information is lost? How would you round instead of truncate?
"""
fare_int = df["fare"].astype(int)
print(fare_int.head(10))

fare_rounded = df["fare"].round().astype(int)
print(fare_rounded.head(10))

# Information lost: decimal paise/cents (fractional fare values) are truncated (cut off toward zero),
# e.g., 7.25 becomes 7 and 71.2833 becomes 71.
# To round instead of truncate: use df["fare"].round().astype(int).

"""
Task 4: Drop all columns that have any missing values.
Print shape before and after.
"""
print("Shape before:", df.shape)
df_clean = df.dropna(axis=1)
print("Shape after:", df_clean.shape)