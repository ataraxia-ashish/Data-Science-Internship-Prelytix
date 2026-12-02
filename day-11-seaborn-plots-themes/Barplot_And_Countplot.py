import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn barplot and countplot
df = sns.load_dataset("tips")

# Barplot (mean tip by day)
plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="day", y="tip")
plt.title("Average Tip by Day")
plt.show()

# Countplot (count of rows by day)
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="day", hue="sex")
plt.title("Count by Day and Sex")
plt.show()
