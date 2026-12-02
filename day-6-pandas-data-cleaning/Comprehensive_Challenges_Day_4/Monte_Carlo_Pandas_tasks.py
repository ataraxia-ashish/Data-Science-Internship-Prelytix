import numpy as np
import pandas as pd

"""
8.4 Monte Carlo with Pandas
Simulate 10,000 game rounds: each round roll 2 dice (sum = score).
Store in a DataFrame with columns: round, die1, die2, total.
(a) GroupBy total -> frequency and probability.
(b) Find probability of getting a sum > 9.
(c) Use pivot_table to show frequency of (die1, die2) combinations.
(d) Export results to Excel with a stats sheet.
"""
np.random.seed(42)
n = 10000

d1 = np.random.randint(1, 7, size=n)
d2 = np.random.randint(1, 7, size=n)

df = pd.DataFrame({
    "round": np.arange(1, n + 1),
    "die1": d1,
    "die2": d2,
    "total": d1 + d2
})
print("First 5 rounds:\n", df.head())

# (a) GroupBy total -> frequency and probability
total_stats = df.groupby("total", as_index=False).agg(
    frequency=("round", "count")
)
total_stats["probability"] = total_stats["frequency"] / n
print("\nFrequency and probability by total:\n", total_stats)

# (b) Find probability of getting a sum > 9
prob_gt_9 = (df["total"] > 9).mean()
print(f"\nProbability of sum > 9: {prob_gt_9:.4f} ({prob_gt_9 * 100:.2f}%)")

# (c) Use pivot_table to show frequency of (die1, die2) combinations
combo_pivot = pd.pivot_table(
    df,
    values="round",
    index="die1",
    columns="die2",
    aggfunc="count",
    fill_value=0
)
print("\n(die1, die2) Combination Frequency Pivot:\n", combo_pivot)

# (d) Export results to Excel with a stats sheet
summary_info = pd.DataFrame({
    "Metric": ["Total Rounds", "Mean Total", "Std Total", "Prob(Sum > 9)"],
    "Value": [n, round(df["total"].mean(), 4), round(df["total"].std(), 4), round(prob_gt_9, 4)]
})

with pd.ExcelWriter("monte_carlo_dice.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="simulations", index=False)
    total_stats.to_excel(writer, sheet_name="stats", index=False)
    combo_pivot.to_excel(writer, sheet_name="combinations")
    summary_info.to_excel(writer, sheet_name="summary", index=False)

print("\nSaved monte_carlo_dice.xlsx")
