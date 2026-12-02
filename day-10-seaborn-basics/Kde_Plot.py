import matplotlib.pyplot as plt
import seaborn as sns

# KDE (Kernel Density Estimate) plot
df = sns.load_dataset("tips")

plt.figure(figsize=(7, 4))
sns.kdeplot(data=df, x="total_bill", hue="smoker", fill=True)
plt.title("KDE Plot of Total Bill by Smoker")
plt.show()
