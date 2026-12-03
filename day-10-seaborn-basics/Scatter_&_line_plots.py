import seaborn as sns
import matplotlib.pyplot as plt

# Load sample dataset
tips = sns.load_dataset('tips')

# Scatter Plot with Hue
sns.scatterplot(data=tips, x='total_bill', y='tip', hue='time',
style='smoker', size='size')
plt.title("Tips vs Total Bill")
plt.show()


# Line Plot with automatic confidence intervals
fmri = sns.load_dataset('fmri')
sns.lineplot(data=fmri, x='timepoint', y='signal', hue='event')
plt.title("FMRI Signal over Time")
plt.show()
