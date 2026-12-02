import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn boxplot, heatmap, and pairplot
df = sns.load_dataset("tips")

# Boxplot
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="day", y="total_bill")
plt.title("Total Bill Boxplot by Day")
plt.show()

# Heatmap of numeric correlations
corr = df[["total_bill", "tip", "size"]].corr()
plt.figure(figsize=(5, 4))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Pairplot
sns.pairplot(df[["total_bill", "tip", "size"]])
plt.show()
