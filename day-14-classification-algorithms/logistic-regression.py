import pandas as pd
import seaborn as sns
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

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

# 3. Train & predict using Logistic Regression
log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train, y_train)
y_pred_log = log_model.predict(X_test)

# 4. Evaluate
print(
    "Logistic Regression Accuracy:", round(accuracy_score(y_test, y_pred_log), 2)
)
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred_log))
