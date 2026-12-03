import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("penguins")

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="bill_length_mm", y="bill_depth_mm", hue="species")
plt.title("Penguin Bill Length vs Bill Depth by Species")
plt.xlabel("Bill Length (mm)")
plt.ylabel("Bill Depth (mm)")
plt.show()

plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="year", y="passengers")
plt.title("Average Passengers Over Years")
plt.xlabel("Year")
plt.ylabel("Passengers")
plt.show()