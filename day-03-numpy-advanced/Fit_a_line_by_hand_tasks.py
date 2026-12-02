import numpy as np

"""
Task 10: Fit a line by hand (machine learning preview)
x = np.array([1., 2., 3., 4., 5.]) and y = np.array([2.1, 3.9, 6.2, 7.8, 10.1]).
Fit y = intercept + slope * x using normal equations and compare with np.polyfit.
"""
x = np.array([1., 2., 3., 4., 5.])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.1])

X = np.column_stack((np.ones(5), x))
w = np.linalg.solve(X.T @ X, X.T @ y)
intercept, slope = w[0], w[1]
print("w [intercept, slope]:", w)

pred_6 = intercept + slope * 6
print("Prediction for x=6:", pred_6)

preds = X @ w
errors = y - preds
sse = np.sum(errors ** 2)
print("Predictions:", preds)
print("Errors:", errors)
print("Sum of squared errors:", sse)

poly_slope, poly_intercept = np.polyfit(x, y, 1)
print("polyfit [intercept, slope]:", [poly_intercept, poly_slope])
print("Matches polyfit:", np.allclose(w, [poly_intercept, poly_slope]))
