# Day 15: Model Selection - Comparing Logistic Regression and Decision Tree on Titanic data
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score, train_test_split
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

# 3. Compare two different models using cross-validation and test accuracy
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree (depth=3)": DecisionTreeClassifier(max_depth=3, random_state=42),
}

# 4. Evaluate and pick the better model
for name, model in models.items():
    cv_scores = cross_val_score(model, X_train, y_train, cv=5)
    model.fit(X_train, y_train)
    test_acc = accuracy_score(y_test, model.predict(X_test))
    print(f"{name} -> CV Accuracy: {round(cv_scores.mean(), 2)}, Test Accuracy: {round(test_acc, 2)}")
