import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn scatterplot with hue, size, and style
df = sns.load_dataset("tips")

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="time",
    size="size",
    style="sex"
)
plt.title("Total Bill vs Tip (Hue, Size, Style)")
plt.show()
