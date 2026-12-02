import numpy as np

"""
Task 5: Predict the shape
For each pair of shapes write down the result shape, or "error", before you check:
(a) (3, 1) and (4,) -> (3, 4)
(b) (5, 4) and (4,) -> (5, 4)
(c) (5, 4) and (5,) -> error
(d) (5, 4) and (5, 1) -> (5, 4)
(e) (3,) and (3, 1) -> (3, 3)
(f) (2, 3, 4) and (3, 1) -> (2, 3, 4)
(g) (2, 3) and (2,) -> error
Check all seven with np.broadcast_shapes inside a loop with try and except ValueError.
"""
pairs = [
    ((3, 1), (4,)),
    ((5, 4), (4,)),
    ((5, 4), (5,)),
    ((5, 4), (5, 1)),
    ((3,), (3, 1)),
    ((2, 3, 4), (3, 1)),
    ((2, 3), (2,))
]

predictions = [(3, 4), (5, 4), "error", (5, 4), (3, 3), (2, 3, 4), "error"]

right = 0
for (s1, s2), pred in zip(pairs, predictions):
    try:
        res = np.broadcast_shapes(s1, s2)
    except ValueError:
        res = "error"
    print(f"{s1} & {s2} -> result: {res} | predicted: {pred}")
    if res == pred:
        right += 1

print(f"Got {right} out of {len(pairs)} right.")
