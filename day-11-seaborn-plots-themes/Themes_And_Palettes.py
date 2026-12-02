import matplotlib.pyplot as plt
import seaborn as sns

# Applying Seaborn themes and color palettes
sns.set_theme(style="whitegrid")
sns.set_palette("Set2")

df = sns.load_dataset("tips")

plt.figure(figsize=(7, 4))
sns.boxplot(data=df, x="day", y="tip", hue="smoker")
plt.title("Tip by Day and Smoker (Whitegrid + Set2)")
plt.show()
