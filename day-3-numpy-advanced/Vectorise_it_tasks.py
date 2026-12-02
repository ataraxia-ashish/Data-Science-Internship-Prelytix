import time
import numpy as np

"""
Task 16: Vectorise it
Create x = np.random.rand(500_000). Calculate x**2 + 2*x + 1 with a loop and with NumPy.
Time both, verify with np.allclose, and print speedup.
"""
x = np.random.rand(500_000)

# (a) for loop
t0 = time.perf_counter()
res_loop = []
for val in x:
    res_loop.append(val**2 + 2*val + 1)
res_loop = np.array(res_loop)
t_loop = time.perf_counter() - t0

# (b) vectorised NumPy expression
t0 = time.perf_counter()
res_vec = x**2 + 2*x + 1
t_vec = time.perf_counter() - t0

print("Match:", np.allclose(res_loop, res_vec))
print(f"Loop time: {t_loop:.4f}s")
print(f"NumPy time: {t_vec:.6f}s")
print(f"NumPy is {t_loop / t_vec:.1f}x faster")
