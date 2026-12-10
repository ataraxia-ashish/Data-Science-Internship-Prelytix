# Day 15: Overfitting and Underfitting - Checking how tree depth affects train vs test accuracy
import pandas as pd
import seaborn as sns
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# 1. Load & prepare clean data
df = sns.load_dataset("titanic")[
    ["survived", "pclass", "sex", "age", "fare"]
].dropna()
df["sex"] = df["sex"].map({"male": 0, "female": 1})
X = df[["pclass", "sex", "age", "fare"]]
y = df["survived"]

# 2. Split into Train (80%) and Test (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Test different max_depth values to observe underfitting, good fit, and overfitting
depths = [1, 3, None]

# 4. Evaluate train vs test accuracy
for depth in depths:
    tree_model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    tree_model.fit(X_train, y_train)

    train_acc = round(accuracy_score(y_train, tree_model.predict(X_train)), 2)
    test_acc = round(accuracy_score(y_test, tree_model.predict(X_test)), 2)

    print(f"max_depth={depth} -> Train Accuracy: {train_acc}, Test Accuracy: {test_acc}")
