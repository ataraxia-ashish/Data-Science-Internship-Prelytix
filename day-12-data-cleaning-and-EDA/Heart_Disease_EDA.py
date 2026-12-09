import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("heart.csv")

# Basic look of dataset 
print(df.head())
print(df.info())
print(df.describe())

# fake zeros in RestingBP and Cholesterol are replaced with NaN, then filled with median
print("RestingBP zeros:", (df["RestingBP"] == 0).sum())
print("Cholesterol zeros:", (df["Cholesterol"] == 0).sum())
print("Duplicates:", df.duplicated().sum())
df["RestingBP"] = df["RestingBP"].replace(0, np.nan)
df["Cholesterol"] = df["Cholesterol"].replace(0, np.nan)
df["RestingBP"] = df["RestingBP"].fillna(df["RestingBP"].median())
df["Cholesterol"] = df["Cholesterol"].fillna(df["Cholesterol"].median())
print(df[["RestingBP", "Cholesterol"]].describe())

# countplot of heart disease by sex
plt.figure(figsize=(7, 4))
sns.countplot(data=df, x="Sex", hue="HeartDisease")
plt.title("Heart Disease Count by Sex")
plt.xlabel("Sex")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# countplot of chest pain type against heart disease
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="ChestPainType", hue="HeartDisease", order=["ASY", "NAP", "ATA", "TA"])
plt.title("Chest Pain Type vs Heart Disease")
plt.xlabel("Chest Pain Type")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# histogram of age split by heart disease
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Age", hue="HeartDisease", bins=20, kde=True)
plt.title("Age Distribution by Heart Disease")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# boxplot of cholesterol across heart disease
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="HeartDisease", y="Cholesterol")
plt.title("Cholesterol by Heart Disease")
plt.xlabel("Heart Disease (0 = No, 1 = Yes)")
plt.ylabel("Cholesterol (mg/dl)")
plt.tight_layout()
plt.show()

# boxplot of max heart rate across ST slope
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="ST_Slope", y="MaxHR", order=["Up", "Flat", "Down"])
plt.title("Max Heart Rate by ST Slope")
plt.xlabel("ST Slope")
plt.ylabel("Max Heart Rate")
plt.tight_layout()
plt.show()

# correlation heatmap of numeric features
corr = df.corr(numeric_only=True)
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Heart Disease Numeric Correlation Heatmap")
plt.tight_layout()
plt.show()

# best plot: age vs max heart rate coloured by heart disease, this is the only one saved
plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="Age", y="MaxHR", hue="HeartDisease", alpha=0.6, s=30)
plt.title("Age vs Max Heart Rate by Heart Disease")
plt.xlabel("Age")
plt.ylabel("Max Heart Rate")
plt.legend(title="Heart Disease", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.savefig("heart_analysis.png", dpi=300)
plt.show()