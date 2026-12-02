import numpy as np

"""
Task 9: Solve and check
Use A = np.array([[2., 1.], [1., 3.]]) and b = np.array([5., 10.]).
(a) Solve 2x + y = 5 and x + 3y = 10 with np.linalg.solve and verify with A @ x and np.allclose.
(b) Print np.linalg.det(A) and the same value rounded to 6 decimals. Why is the raw value not exactly 5?
(c) Print A @ np.linalg.inv(A). Is it exactly the identity? Check with np.allclose(..., np.eye(2)).
(d) Print the length of the vector [3., 4.] with np.linalg.norm.
Bonus: let M = np.array([[1., 2.], [2., 4.]]) and S = M.T @ M. Print np.linalg.eigvalsh(S).
"""
A = np.array([[2., 1.], [1., 3.]])
b = np.array([5., 10.])

# (a) solve Ax = b
x = np.linalg.solve(A, b)
print("x:", x)
print("Verified:", np.allclose(A @ x, b))

# (b) determinant
det_A = np.linalg.det(A)
print("Raw det:", det_A)
print("Rounded det:", round(det_A, 6))
# Floating-point arithmetic uses binary approximations, leaving tiny rounding noise around 5.0.

# (c) A @ inv(A)
prod = A @ np.linalg.inv(A)
print(prod)
print("Exact identity:", np.array_equal(prod, np.eye(2)))
print("Close to identity:", np.allclose(prod, np.eye(2)))

# (d) norm of [3., 4.]
print("Norm:", np.linalg.norm(np.array([3., 4.])))

# Bonus
M = np.array([[1., 2.], [2., 4.]])
S = M.T @ M
eigvals = np.linalg.eigvalsh(S)
print("Eigenvalues of S:", eigvals)
# Yes, eigenvalues are non-negative (0 and 25) because S = M.T @ M is positive semi-definite.
# M has rank 1 (row 2 is 2 * row 1), so M is singular (determinant = 0) and has a 0 eigenvalue.
