import matplotlib.pyplot as plt
import seaborn as sns

"""
Task 1: Set a clean theme and palette, then plot a barplot and countplot
on the tips dataset.
"""
sns.set_theme(style="darkgrid")
sns.set_palette("pastel")

df = sns.load_dataset("tips")

plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="day", y="total_bill")
plt.title("Average Total Bill by Day")
plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="day")
plt.title("Number of Bills per Day")
plt.show()

"""
Task 2: Create a boxplot of total_bill across days, a correlation heatmap,
and a pairplot on numeric columns.
"""
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="day", y="total_bill", hue="time")
plt.title("Total Bill Boxplot by Day and Time")
plt.show()

num_df = df[["total_bill", "tip", "size"]].corr()
plt.figure(figsize=(5, 4))
sns.heatmap(num_df, annot=True, cmap="Blues")
plt.title("Numeric Feature Correlation")
plt.show()

sns.pairplot(df[["total_bill", "tip", "size"]], hue="sex")
plt.show()
