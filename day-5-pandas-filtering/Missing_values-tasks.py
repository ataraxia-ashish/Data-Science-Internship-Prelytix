import numpy as np
import pandas as pd
import seaborn as sns

"""
Task 1: On the Titanic dataset:
(a) find % missing per column,
(b) drop columns with >50% missing,
(c) fill Age with median grouped by Pclass.
"""
df = sns.load_dataset("titanic")

# (a) % missing per column
pct = (df.isnull().sum() / len(df)) * 100
print(pct.round(2))

# (b) drop columns with >50% missing
drop_cols = pct[pct > 50].index
df = df.drop(columns=drop_cols)
print("Dropped:", list(drop_cols))

# (c) fill age with median grouped by pclass
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
print("Age nulls left:", df["age"].isnull().sum())

"""
Task 2: Create a DataFrame with intentional NaN values.
Compare dropna(), fillna(0), fillna(mean), and interpolate() — show the result of each.
"""
df2 = pd.DataFrame({
    "A": [10.0, np.nan, 30.0, 40.0, np.nan],
    "B": [np.nan, 20.0, np.nan, 50.0, 60.0]
})
print("Original:\n", df2)
print("dropna():\n", df2.dropna())
print("fillna(0):\n", df2.fillna(0))
print("fillna(mean):\n", df2.fillna(df2.mean()))
print("interpolate():\n", df2.interpolate())

"""
Task 3: Use df.fillna(df.mean()) to fill all numeric nulls at once.
Then use df.fillna(df.mode().iloc[0]) for non-numeric nulls.
"""
df3 = pd.DataFrame({
    "Score": [80.0, np.nan, 90.0, np.nan],
    "Grade": ["A", "B", np.nan, "A"],
    "City": ["Pune", np.nan, "Mumbai", "Pune"]
})

num_cols = df3.select_dtypes(include="number").columns
df3[num_cols] = df3[num_cols].fillna(df3[num_cols].mean())

cat_cols = df3.select_dtypes(exclude="number").columns
df3[cat_cols] = df3[cat_cols].fillna(df3[cat_cols].mode().iloc[0])
print("Cleaned:\n", df3)