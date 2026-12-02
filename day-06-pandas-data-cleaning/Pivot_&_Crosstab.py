import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# Task 1: Pivot table: mean and std of age grouped by pclass (rows) and survived (columns), with totals
age_pivot = pd.pivot_table(
    df,
    values="age",
    index="pclass",
    columns="survived",
    aggfunc=["mean", "std"],
    margins=True
)
print("Age pivot table (mean and std):\n", age_pivot)

# Task 2: Crosstab showing percentage survival by sex and embarked port
surv_pct = pd.crosstab(
    index=df["sex"],
    columns=df["embarked"],
    values=df["survived"],
    aggfunc="mean"
) * 100
print("\nSurvival rate (%) by sex and embarked port:\n", surv_pct.round(2))

# Highest survival rate combination
best_sex = surv_pct.stack().idxmax()
best_pct = surv_pct.stack().max()
print("Highest survival rate:", best_sex, "->", round(best_pct, 2), "%")

# Task 3: Pivot Titanic to show total fare collected per class per embarkation port
fare_pivot = pd.pivot_table(
    df,
    values="fare",
    index="pclass",
    columns="embarked",
    aggfunc="sum",
    fill_value=0
)
print("\nTotal fare by pclass and embarked port:\n", fare_pivot.round(2))

# Port that generated the most revenue in each class
top_port = fare_pivot.idxmax(axis=1)
print("\nTop revenue port per class:\n", top_port)