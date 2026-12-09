import pandas as pd
import seaborn as sns
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

# 1. Load & prepare clean data (predicting continuous 'fare')
df = sns.load_dataset("titanic")[["fare", "pclass", "sex", "age"]].dropna()
df["sex"] = df["sex"].map({"male": 0, "female": 1})

X = df[["pclass", "sex", "age"]]
y = df["fare"]

# 2. Split into Train (80%) and Test (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Train & predict using Decision Tree Regressor
tree_reg = DecisionTreeRegressor(max_depth=3, random_state=42)
tree_reg.fit(X_train, y_train)
y_pred_tree = tree_reg.predict(X_test)

# 4. Evaluate
print("Decision Tree Regressor MAE ($):", round(mean_absolute_error(y_test, y_pred_tree), 2))
print("Decision Tree Regressor R2 Score:", round(r2_score(y_test, y_pred_tree), 2))