import seaborn as sns
import matplotlib.pyplot as plt
penguins = sns.load_dataset('penguins')
tips = sns.load_dataset('tips')


# Distribution: Histogram + KDE
sns.histplot(data=penguins, x='body_mass_g', kde=True, hue='species')
plt.title("Body Mass Distribution")
plt.show()


# Categorical: Countplot (frequency)
sns.countplot(data=tips, x='day', hue='sex')
plt.title("Count of Customers by Day and Sex")
plt.show()


# Categorical: Boxplot (spread and outliers)
sns.boxplot(data=tips, x='day', y='total_bill', hue='smoker')
plt.title("Total Bill Distribution by Day")
plt.show()
