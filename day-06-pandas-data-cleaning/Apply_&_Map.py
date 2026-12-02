import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# Task 1: Replace 'embarked' codes (C/Q/S) with full names using map
ports = {
    "C": "Cherbourg",
    "Q": "Queenstown",
    "S": "Southampton"
}
df["embarked_full"] = df["embarked"].map(ports)
print(df[["embarked", "embarked_full"]].head(10))

# Task 2: Use apply (axis=1) to create 'Outcome'
def get_outcome(row):
    if row["survived"] == 1 and row["fare"] > 50:
        return "Survived-Rich"
    elif row["survived"] == 1:
        return "Survived-Poor"
    elif row["fare"] > 50:
        return "Died-Rich"
    else:
        return "Died-Poor"

df["Outcome"] = df.apply(get_outcome, axis=1)
print("\nOutcome counts:\n", df["Outcome"].value_counts())

# Task 3: pd.cut (5 equal-width age bins) vs pd.qcut (5 quantile-based age bins)
cut_bins = pd.cut(df["age"], bins=5)
qcut_bins = pd.qcut(df["age"], q=5)

print("\npd.cut counts (equal-width age ranges):\n", cut_bins.value_counts().sort_index())
print("\npd.qcut counts (roughly equal passenger count per bin):\n", qcut_bins.value_counts().sort_index())

# Comparison:
# pd.cut creates bins of equal age width, so middle age bins get many passengers while older bins get few.
# pd.qcut adjusts bin widths so each bin has nearly the same number of non-null passengers.

# Task 4: Round every numeric cell in a DataFrame to 2 decimal places using df.map (without loops)
num_df = pd.DataFrame({
    "a": [1.2345, 6.7891, 3.4567],
    "b": [10.9876, 5.4321, 8.1111]
})

rounded_df = num_df.map(lambda x: round(x, 2))
print("\nRounded DataFrame:\n", rounded_df)