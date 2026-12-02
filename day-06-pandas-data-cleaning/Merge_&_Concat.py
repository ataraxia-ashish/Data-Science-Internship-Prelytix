import pandas as pd
import seaborn as sns

# Task 1: Students and Grades tables -> all 4 join types (inner, left, right, outer)
students = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "name": ["Aarav", "Riya", "Kabir", "Mira"],
    "age": [16, 17, 16, 17]
})

grades = pd.DataFrame({
    "id": [1, 1, 2, 5],
    "subject": ["Math", "Science", "Math", "Math"],
    "marks": [85, 90, 78, 88]
})

inner_df = pd.merge(students, grades, on="id", how="inner")
left_df = pd.merge(students, grades, on="id", how="left")
right_df = pd.merge(students, grades, on="id", how="right")
outer_df = pd.merge(students, grades, on="id", how="outer")

print("Inner join rows:", len(inner_df))
print(inner_df)

print("\nLeft join rows:", len(left_df))
print(left_df)

print("\nRight join rows:", len(right_df))
print(right_df)

print("\nOuter join rows:", len(outer_df))
print(outer_df)

# Row count difference:
# - Inner keeps only matching ids (1 appears twice in grades, so id 1 gives 2 rows; id 2 gives 1 row -> 3 rows).
# - Left keeps all students; unmatched students (3, 4) get NaN for subject/marks, while id 1 repeats -> 5 rows.
# - Right keeps all grades; unmatched grade id 5 gets NaN for name/age -> 4 rows.
# - Outer keeps all ids from both tables (1, 2, 3, 4, 5) with NaN where no match exists -> 6 rows.

# Task 2: Two monthly sales DataFrames -> add Month column -> concatenate
m1 = pd.DataFrame({
    "Product": ["Pen", "Book"],
    "Sales": [200, 500]
})
m1["Month"] = "Jan"

m2 = pd.DataFrame({
    "Product": ["Pen", "Bag"],
    "Sales": [300, 900]
})
m2["Month"] = "Feb"

yearly = pd.concat([m1, m2], ignore_index=True)
print("\nConcatenated sales:\n", yearly)

# Task 3: Merge Titanic with pclass -> class_label and verify all rows have a label
df = sns.load_dataset("titanic")

labels = pd.DataFrame({
    "pclass": [1, 2, 3],
    "class_label": ["First", "Second", "Third"]
})

merged_df = pd.merge(df, labels, on="pclass", how="left")
print("\nMissing class_label count:", merged_df["class_label"].isnull().sum())
print(merged_df[["pclass", "class_label", "sex", "fare"]].head())

# Task 4: Detect duplicate rows after a merge and remove them
a = pd.DataFrame({
    "id": [1, 2],
    "item": ["A", "B"]
})
b = pd.DataFrame({
    "id": [1, 1, 2],
    "score": [10, 10, 20]
})

dup_merged = pd.merge(a, b, on="id", how="inner")
print("\nDuplicate rows found:", dup_merged.duplicated().sum())
print(dup_merged[dup_merged.duplicated()])

clean_merged = dup_merged.drop_duplicates()
print("\nAfter drop_duplicates:\n", clean_merged)