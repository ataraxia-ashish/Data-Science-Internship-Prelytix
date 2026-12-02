import numpy as np

"""
7.3 Temperature Normalisation:
Create a 7×24 array representing hourly temperatures for a week
(random floats 15–40°C). Normalise each day's temperatures to
the range [0, 1] and verify each row's min is 0 and max is 1.
"""
temps = np.random.uniform(15, 40, size=(7, 24))
mins = temps.min(axis=1, keepdims=True)
maxs = temps.max(axis=1, keepdims=True)
norm_temps = (temps - mins) / (maxs - mins)
print(norm_temps)
print(norm_temps.min(axis=1))
print(norm_temps.max(axis=1))