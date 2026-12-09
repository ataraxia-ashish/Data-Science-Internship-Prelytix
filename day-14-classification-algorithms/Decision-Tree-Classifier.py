import pandas as pd
import seaborn as sns
from sklearn.metrics import accuracy_score, confusion_matrix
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

# 3. Train & predict using Decision Tree (max_depth limits tree size for readabi
tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train, y_train)
y_pred_tree = tree_model.predict(X_test)

# 4. Evaluate
print("Decision Tree Accuracy:", round(accuracy_score(y_test, y_pred_tree), 2))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred_tree))