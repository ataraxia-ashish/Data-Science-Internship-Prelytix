import numpy as np
import pandas as pd
import seaborn as sns

# Load Titanic dataset (or use pd.read_csv("tested.csv") with matching column names)
df = sns.load_dataset("titanic")

# ==========================================
# Task 1: Complete Titanic EDA
# clean -> feature engineer -> groupby analysis -> export clean CSV and Excel (Data + Stats)
# ==========================================

# 1. Clean
df = df.drop(columns=["deck"])
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

# 2. Feature engineer
df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(
    df["age"] < 18,
    "Child",
    np.where(df["age"] <= 60, "Adult", "Senior")
)

# 3. Groupby analysis
stats = df.groupby(["pclass", "sex"], as_index=False).agg(
    passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    avg_age=("age", "mean"),
    avg_fare=("fare", "mean")
)
stats["survival_rate"] = (stats["survival_rate"] * 100).round(2)
stats["avg_age"] = stats["avg_age"].round(2)
stats["avg_fare"] = stats["avg_fare"].round(2)
print("Groupby Analysis:\n", stats)

# 4. Export clean CSV and Excel with 2 sheets (Data + Stats)
df.to_csv("titanic_clean.csv", index=False)

with pd.ExcelWriter("titanic_eda.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Data", index=False)
    stats.to_excel(writer, sheet_name="Stats", index=False)

print("Saved titanic_clean.csv and titanic_eda.xlsx")

# ==========================================
# Task 2: Save three subsets of Titanic (by pclass) to separate CSV files using a loop
# ==========================================
for p in [1, 2, 3]:
    sub = df[df["pclass"] == p]
    fname = f"titanic_pclass_{p}.csv"
    sub.to_csv(fname, index=False)
    print(f"Saved {fname} with {len(sub)} rows")