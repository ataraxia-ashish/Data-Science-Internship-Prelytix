# Day 15: Clustering Basics - Grouping Titanic passengers using K-Means (unsupervised learning)
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Load & prepare clean data (no target 'y' needed for clustering)
df = sns.load_dataset("titanic")[["pclass", "age", "fare"]].dropna()

# 2. Scale features so fare and age are on a similar range
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# 3. Train K-Means model to find 3 passenger groups
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)

# 4. Inspect cluster counts and average values per cluster
print("Passengers in each cluster:")
print(df["cluster"].value_counts())
print("\nAverage feature values per cluster:")
print(round(df.groupby("cluster").mean(), 2))
