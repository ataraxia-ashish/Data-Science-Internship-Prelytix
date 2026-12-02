import pandas as pd
import seaborn as sns

titanic = sns.load_dataset("titanic")

"""
Task 1: From Titanic, use .loc to extract passengers in rows 10–20
with only age, sex, fare, survived columns.
"""
rows = titanic.loc[10:20, ["age", "sex", "fare", "survived"]]
print(rows)

"""
Task 2: Use .iloc to extract the bottom-right 5×3 sub-matrix
of the Titanic DataFrame.
"""
bottom_right = titanic.iloc[-5:, -3:]
print(bottom_right)

"""
Task 3: Filter: female passengers in 1st class who survived.
Print count and average fare.
"""
f1 = (
    (titanic["sex"] == "female")
    & (titanic["pclass"] == 1)
    & (titanic["survived"] == 1)
)
f2 = titanic[f1]
print("Count:", len(f2))
print("Average fare:", f2["fare"].mean())

"""
Task 4: Use .query() to find passengers with fare > 200
OR (pclass==1 AND age < 10). How many are there?
"""
result = titanic.query("fare > 200 or (pclass == 1 and age < 10)")
print("Count:", len(result))
print(result[["age", "sex", "pclass", "fare", "survived"]])

"""
Task 5: From a 6×4 student marks DataFrame, select students
where ALL 4 subject marks exceed 60.
"""
marks_df = pd.DataFrame({
    "Math": [75, 58, 82, 65, 90, 45],
    "Science": [68, 74, 79, 59, 88, 62],
    "English": [72, 80, 85, 64, 91, 55],
    "History": [64, 69, 77, 70, 86, 50]
})
above_60 = (marks_df > 60).all(axis=1)
print(marks_df[above_60])