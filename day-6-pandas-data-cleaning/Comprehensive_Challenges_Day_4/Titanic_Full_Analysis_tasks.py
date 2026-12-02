import numpy as np
import pandas as pd
import seaborn as sns

"""
8.2 Titanic Full Analysis
Start with raw Titanic data (seaborn).
(a) Clean all missing values with justified strategies.
(b) Add: FamilySize, IsAlone, AgeGroup, FareBand (pd.qcut, 4 bins).
(c) Crosstab: survival by AgeGroup x Sex.
(d) GroupBy pclass: mean age, mean fare, survival rate, passenger count.
(e) Merge with a class_info DataFrame (pclass -> label, deck_level).
(f) Export: titanic_final.csv + pivot table to Excel.
"""
df = sns.load_dataset("titanic")

# (a) Clean all missing values with justified strategies
# 'deck' has >75% missing values, so drop it instead of guessing
df = df.drop(columns=["deck"])

# Fill 'age' with median per pclass (age varies by passenger class and median avoids outliers)
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))

# Fill categorical port columns with mode (most frequent port)
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

print("Remaining missing values:\n", df.isnull().sum())

# (b) Add: FamilySize, IsAlone, AgeGroup, FareBand (pd.qcut, 4 bins)
df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(
    df["age"] < 18,
    "Child",
    np.where(df["age"] <= 60, "Adult", "Senior")
)
df["FareBand"] = pd.qcut(df["fare"], q=4, labels=["Low", "Medium", "High", "Very High"])

# (c) Crosstab: survival by AgeGroup x Sex
ct = pd.crosstab(df["AgeGroup"], df["sex"], values=df["survived"], aggfunc="mean") * 100
print("\nSurvival Rate (%) by AgeGroup x Sex:\n", ct.round(2))

# (d) GroupBy pclass: mean age, mean fare, survival rate, passenger count
pclass_stats = df.groupby("pclass", as_index=False).agg(
    mean_age=("age", "mean"),
    mean_fare=("fare", "mean"),
    survival_rate=("survived", "mean"),
    passenger_count=("survived", "count")
)
pclass_stats["mean_age"] = pclass_stats["mean_age"].round(2)
pclass_stats["mean_fare"] = pclass_stats["mean_fare"].round(2)
pclass_stats["survival_rate"] = (pclass_stats["survival_rate"] * 100).round(2)
print("\nStats by pclass:\n", pclass_stats)

# (e) Merge with a class_info DataFrame (pclass -> label, deck_level)
class_info = pd.DataFrame({
    "pclass": [1, 2, 3],
    "label": ["First Class", "Second Class", "Third Class"],
    "deck_level": ["Upper Decks (A-E)", "Middle Decks (D-F)", "Lower Decks (E-G)"]
})

df = pd.merge(df, class_info, on="pclass", how="left")
print("\nMerged class_info preview:\n", df[["pclass", "label", "deck_level"]].head())

# (f) Export: titanic_final.csv + pivot table to Excel
df.to_csv("titanic_final.csv", index=False)

pivot_out = pd.pivot_table(
    df,
    values="survived",
    index="label",
    columns="sex",
    aggfunc="mean"
) * 100

with pd.ExcelWriter("titanic_pivot.xlsx", engine="openpyxl") as writer:
    pivot_out.round(2).to_excel(writer, sheet_name="Survival_Pivot")

print("\nSaved titanic_final.csv and titanic_pivot.xlsx")
