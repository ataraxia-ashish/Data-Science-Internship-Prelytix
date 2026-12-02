import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# Task 1: Sort Titanic by fare descending. Top 10 highest-paying passengers.
# Note: seaborn's titanic dataset does not have a 'name' column, so we print available info (sex, age, fare, class).
top10 = df.sort_values(by="fare", ascending=False).head(10)
print(top10[["sex", "age", "fare", "class"]])

# Task 2: Sort by pclass ascending, then by age descending within each class.
# Youngest in each class (smallest age value).
sorted_df = df.sort_values(by=["pclass", "age"], ascending=[True, False])
print(sorted_df[["pclass", "age", "sex", "class"]].head(15))

youngest = df.sort_values(by="age", ascending=True).groupby("pclass", as_index=False).first()
print(youngest[["pclass", "age", "sex", "class"]])

# Task 3: Add a rank column to a 10-student marks DataFrame (rank 1 = best).
# Try all 5 rank methods and compare results for tied students.
marks = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
    "Marks": [85, 72, 85, 90, 60, 72, 95, 72, 50, 85]
})

marks["rank_average"] = marks["Marks"].rank(ascending=False, method="average")
marks["rank_min"] = marks["Marks"].rank(ascending=False, method="min")
marks["rank_max"] = marks["Marks"].rank(ascending=False, method="max")
marks["rank_first"] = marks["Marks"].rank(ascending=False, method="first")
marks["rank_dense"] = marks["Marks"].rank(ascending=False, method="dense")

print(marks)