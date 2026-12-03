import seaborn as sns
import matplotlib.pyplot as plt
titanic = sns.load_dataset('titanic')


# Heatmap (Correlation Matrix)
numeric_df = titanic.select_dtypes(include='number')
corr = numeric_df.corr()
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f',
linewidths=0.5)
plt.title("Titanic Correlation Heatmap")
plt.show()


# Pairplot
penguins = sns.load_dataset('penguins')
sns.pairplot(penguins, hue='species')
plt.show()