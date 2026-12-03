import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Correlation heatmap for numeric columns of 'tips' with 'viridis'
tips = sns.load_dataset("tips")
corr = tips.corr(numeric_only=True)

plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, cmap="viridis")
plt.title("Tips Dataset Correlation Heatmap")
plt.show()

# Task 2: Pairplot for 'iris' colored by 'species'
iris = sns.load_dataset("iris")

sns.pairplot(iris, hue="species")
plt.show()