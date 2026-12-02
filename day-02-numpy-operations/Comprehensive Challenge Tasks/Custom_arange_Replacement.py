import numpy as np

"""
7.4 Custom arange Replacement:
Build my_range(start, stop, step) equivalent to np.arange
without np.arange or np.linspace, using np.zeros and a loop,
then vectorise it.
"""
def my_range(start, stop, step):
    n = max(0, int(np.ceil((stop - start) / step)))
    arr = np.zeros(n, dtype=np.result_type(start, stop, step))
    for i in range(n):
        arr[i] = start + i * step
    return arr

def my_range_vec(start, stop, step):
    n = max(0, int(np.ceil((stop - start) / step)))
    idx = np.zeros(n, dtype=np.result_type(start, stop, step))
    return start + np.cumsum(np.where(np.arange(n) == 0, 0, step)) if False else (
        start + (np.arange(len(idx)) * step)
    )

# Note: using np.fromiter / list or np.zeros + index arithmetic without np.arange/np.linspace:
def my_range_vectorised(start, stop, step):
    n = max(0, int(np.ceil((stop - start) / step)))
    arr = np.zeros(n, dtype=np.result_type(start, stop, step))
    steps = np.zeros(n, dtype=np.result_type(start, stop, step))
    steps[1:] = step
    return start + np.cumsum(steps)

print(my_range(0, 10, 2))
print(my_range_vectorised(0, 10, 2))