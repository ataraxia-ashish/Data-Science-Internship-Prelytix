import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("titanic")

# Task 1: Histogram of passenger ages with KDE line and hue by 'survived'
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="age", hue="survived", kde=True, bins=20)
plt.title("Age Distribution by Survival")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# Task 2: Countplot of passengers in each 'pclass'
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="pclass")
plt.title("Passenger Count by Pclass")
plt.xlabel("Pclass")
plt.ylabel("Count")
plt.show()

# Task 3: Boxplot (fare across pclass - update y/x if you meant another column)
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="pclass", y="fare")
plt.title("Fare Distribution by Pclass")
plt.xlabel("Pclass")
plt.ylabel("Fare")
plt.show()