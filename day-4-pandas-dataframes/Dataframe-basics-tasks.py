import pandas as pd
import seaborn as sns

"""
Task 1: Create a 5-student DataFrame with columns: Name, Age, Math, Science, English.
Calculate and add a Total column.
"""
students = pd.DataFrame({
    "Name": ["Aarav", "Riya", "Kabir", "Mira", "Om"],
    "Age": [16, 17, 16, 17, 16],
    "Math": [85, 78, 92, 68, 74],
    "Science": [80, 84, 89, 72, 70],
    "English": [76, 88, 81, 79, 65]
})
students["Total"] = students[["Math", "Science", "English"]].sum(axis=1)
print(students)

"""
Task 2: Load the Titanic dataset (seaborn).
Print shape, dtypes, and count of missing values per column.
"""
titanic = sns.load_dataset("titanic")
print(titanic.shape)
print(titanic.dtypes)
print(titanic.isnull().sum())

"""
Task 3: Use describe() to find: which numeric column has the highest standard deviation?
Which has the most skewed distribution?
"""
desc = titanic.describe()
print(desc)

# Highest standard deviation among numeric columns
highest_std_col = desc.loc["std"].idxmax()
print("Highest std column:", highest_std_col)

# Most skewed distribution (comparing mean vs 50% median relative to std / range)
# Note: in seaborn's titanic dataset, 'fare' is strongly right-skewed (mean is much higher than 50% median).
print(titanic.skew(numeric_only=True))

"""
Task 4: Write a function df_summary(df) that prints: shape, column names,
dtypes, null count per column, and first 3 rows.
"""
def df_summary(df):
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print("Dtypes:\n", df.dtypes)
    print("Nulls:\n", df.isnull().sum())
    print("First 3 rows:\n", df.head(3))

df_summary(students)