import pandas as pd

"""
Task 1: Create a Series of 7 temperatures (float) with days of the week as index.
Find the hottest and coldest day using .idxmax() and .idxmin().
"""
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temps = pd.Series([31.5, 34.0, 29.8, 35.2, 33.1, 28.4, 30.6], index=days, dtype=float)
print(temps)
print("Hottest day:", temps.idxmax())
print("Coldest day:", temps.idxmin())

"""
Task 2: Create two Series with overlapping indices. Add them — explain where NaN appears
and how to fill it using .add(fill_value=0).
"""
s1 = pd.Series([10, 20, 30], index=["a", "b", "c"])
s2 = pd.Series([5, 15, 25], index=["b", "c", "d"])

print(s1 + s2)
# NaN appears at indices "a" and "d" because "a" is only in s1 and "d" is only in s2,
# pandas cannot pair them during standard index alignment.

print(s1.add(s2, fill_value=0))

"""
Task 3: From the Series [45,82,67,55,91,38,74], filter all values above the mean.
Print both the mask and the filtered values.
"""
scores = pd.Series([45, 82, 67, 55, 91, 38, 74])
mask = scores > scores.mean()
print(mask)
print(scores[mask])