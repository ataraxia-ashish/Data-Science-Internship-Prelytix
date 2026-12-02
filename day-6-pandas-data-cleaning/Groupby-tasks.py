import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# Task 1: Survival rate by sex, by pclass, and by (sex x pclass)
by_sex = df.groupby("sex")["survived"].mean()
print("Survival rate by sex:\n", by_sex)

by_pclass = df.groupby("pclass")["survived"].mean()
print("\nSurvival rate by pclass:\n", by_pclass)

by_both = df.groupby(["sex", "pclass"])["survived"].mean()
print("\nSurvival rate by sex and pclass:\n", by_both)

# Highest survival rate group (female passengers in 1st class)
best_group = by_both.idxmax()
best_rate = by_both.max()
print("\nHighest survival rate group:", best_group, "->", best_rate)

# Task 2: Mean, median, and std of fares for each pclass in a single .agg() call
fare_stats = df.groupby("pclass")["fare"].agg(["mean", "median", "std"])
print("\nFare stats by pclass:\n", fare_stats)

# Task 3: class_median_age using transform, then IsOlderThanClassMedian flag
df["class_median_age"] = df.groupby("pclass")["age"].transform("median")
df["IsOlderThanClassMedian"] = (df["age"] > df["class_median_age"]).astype(int)
print("\nAge and median flag:\n", df[["age", "pclass", "class_median_age", "IsOlderThanClassMedian"]].head(10))

# Task 4: Filter out passenger classes with fewer than 200 passengers
big_classes = df.groupby("pclass").filter(lambda g: len(g) >= 200)
print("\nRemaining passengers:", len(big_classes))

# Task 5: Group by embarked port -> total passengers, survival rate, average fare
port_summary = df.groupby("embarked").agg(
    total_passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    avg_fare=("fare", "mean")
).sort_values(by="survival_rate", ascending=False)
print("\nSummary by embarked port:\n", port_summary)