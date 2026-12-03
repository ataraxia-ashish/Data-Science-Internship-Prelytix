import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("diamonds")

# (a) Countplot of diamond 'cut' types
plt.figure(figsize=(7, 4))
sns.countplot(data=df, x="cut", order=["Fair", "Good", "Very Good", "Premium", "Ideal"])
plt.title("Diamond Count by Cut")
plt.xlabel("Cut")
plt.ylabel("Count")
plt.show()

# (b) Boxplot comparing 'price' across 'color' grades
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="color", y="price", order=["D", "E", "F", "G", "H", "I", "J"])
plt.title("Diamond Price by Color Grade")
plt.xlabel("Color")
plt.ylabel("Price ($)")
plt.show()

# (c) Scatterplot of 'carat' vs 'price', hue by 'clarity'
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="carat", y="price", hue="clarity", alpha=0.4, s=15)
plt.title("Carat vs Price by Clarity")
plt.xlabel("Carat")
plt.ylabel("Price ($)")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()

# (d) Correlation heatmap for all numeric features
corr = df.corr(numeric_only=True)
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Diamonds Numeric Correlation Heatmap")
plt.tight_layout()
plt.show()

# (e) Save best plot as 'diamonds_analysis.png'
plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="carat", y="price", hue="clarity", alpha=0.4, s=15)
plt.title("Diamond Price vs Carat by Clarity")
plt.xlabel("Carat")
plt.ylabel("Price ($)")
plt.legend(title="Clarity", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()

plt.savefig("diamonds_analysis.png", dpi=300)
plt.show()