import time
import numpy as np

"""
Task 17: Memory and precision
Create a64 = np.random.rand(1_000_000) and a32 = a64.astype(np.float32).
Compare nbytes, squaring speed, 0.1 representation, and sum of 1,000,000 copies of 0.1.
"""
a64 = np.random.rand(1_000_000)
a32 = a64.astype(np.float32)

print("float64 nbytes:", a64.nbytes)
print("float32 nbytes:", a32.nbytes)

t0 = time.perf_counter()
_ = a64 ** 2
t64 = time.perf_counter() - t0

t0 = time.perf_counter()
_ = a32 ** 2
t32 = time.perf_counter() - t0
print(f"Square time float64: {t64:.6f}s | float32: {t32:.6f}s")

print(f"float32(0.1): {np.float32(0.1):.20f}")
print(f"float64(0.1): {np.float64(0.1):.20f}")

sum32 = np.full(1_000_000, 0.1, dtype=np.float32).sum()
sum64 = np.full(1_000_000, 0.1, dtype=np.float64).sum()
print("Sum 1M of 0.1 (float32):", sum32)
print("Sum 1M of 0.1 (float64):", sum64)

# Choice for training a model:
# float32 is standard for training neural networks because it uses half the memory,
# runs much faster on GPUs, and provides enough precision for gradients and weights.
