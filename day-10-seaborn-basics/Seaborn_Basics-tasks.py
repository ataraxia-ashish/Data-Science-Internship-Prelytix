import matplotlib.pyplot as plt
import seaborn as sns

"""
Task 1: Load the tips dataset and create a scatterplot with total_bill on x,
tip on y, colored by day, with marker size based on size.
"""
df = sns.load_dataset("tips")

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="total_bill", y="tip", hue="day", size="size")
plt.title("Tips Scatterplot by Day and Party Size")
plt.show()

"""
Task 2: Create a KDE plot of tip values grouped by time (Lunch vs Dinner).
"""
plt.figure(figsize=(7, 4))
sns.kdeplot(data=df, x="tip", hue="time", fill=True)
plt.title("Tip Distribution by Time")
plt.show()
