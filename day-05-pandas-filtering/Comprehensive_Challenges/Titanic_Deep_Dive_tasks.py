import numpy as np
import pandas as pd
import seaborn as sns

"""
7.2 Titanic Deep Dive
Load Titanic via seaborn.
(a) Fill all missing values appropriately.
(b) Add FamilySize and IsAlone.
(c) Filter: children (<18) who survived in 3rd class.
(d) What % of women in 1st class survived?
(e) Export cleaned DataFrame to titanic_clean.csv.
"""
df = sns.load_dataset("titanic")

# (a) Fill all missing values appropriately
# Drop 'deck' (>75% missing) before filling remaining columns
df = df.drop(columns=["deck"])

# Fill numeric columns with median (grouped by pclass for age)
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))

# Fill categorical/object columns with mode
for col in ["embarked", "embark_town"]:
    df[col] = df[col].fillna(df[col].mode()[0])

print("Remaining nulls:\n", df.isnull().sum())

# (b) Add FamilySize and IsAlone
df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)

# (c) Filter: children (<18) who survived in 3rd class
mask_child = (df["age"] < 18) & (df["survived"] == 1) & (df["pclass"] == 3)
children_3rd = df[mask_child]
print("\nChildren (<18) who survived in 3rd class:", len(children_3rd))
print(children_3rd[["age", "sex", "pclass", "survived", "FamilySize"]])

# (d) What % of women in 1st class survived?
mask_women_1st = (df["sex"] == "female") & (df["pclass"] == 1)
pct_survived = df.loc[mask_women_1st, "survived"].mean() * 100
print(f"\n% of women in 1st class who survived: {pct_survived:.2f}%")

# (e) Export cleaned DataFrame to titanic_clean.csv
df.to_csv("titanic_clean.csv", index=False)
print("Exported titanic_clean.csv")