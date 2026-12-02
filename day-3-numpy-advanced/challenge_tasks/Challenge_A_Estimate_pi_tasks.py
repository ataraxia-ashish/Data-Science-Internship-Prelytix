import numpy as np

"""
Challenge A: Estimate pi with Monte Carlo
Run np.random.seed(0). For N = 1,000, 10,000, 100,000 and 1,000,000,
generate N random points (x, y) in the unit square and estimate pi.
"""
np.random.seed(0)

for N in [1_000, 10_000, 100_000, 1_000_000]:
    pts = np.random.rand(N, 2)
    inside = np.sum(pts[:, 0]**2 + pts[:, 1]**2 <= 1)
    pi_est = 4 * inside / N
    print(f"N = {N:>9}: pi estimate = {pi_est:.6f}")

# As N grows, the estimate gets closer and converges toward the true value of pi (~3.141593).
