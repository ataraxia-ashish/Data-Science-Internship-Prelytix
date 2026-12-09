import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Load & prepare clean data (predicting continuous 'fare')
df = sns.load_dataset("titanic")[["fare", "pclass", "sex", "age"]].dropna()
df["sex"] = df["sex"].map({"male": 0, "female": 1})

X = df[["pclass", "sex", "age"]]
y = df["fare"]

# 2. Split into Train (80%) and Test (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Train & predict using Linear Regression
lin_model = LinearRegression()
lin_model.fit(X_train, y_train)
y_pred_lin = lin_model.predict(X_test)

# 4. Evaluate
print("Linear Regression MAE ($):", round(mean_absolute_error(y_test, y_pred_lin), 2))
print("Linear Regression R2 Score:", round(r2_score(y_test, y_pred_lin), 2))