import os
import numpy as np

"""
Task 14: Save and load
Run np.random.seed(1) and create data = np.round(np.random.rand(20, 5), 4).
Save as data.npy and data.csv, load back, compare sizes, print first line, and remove files.
"""
np.random.seed(1)
data = np.round(np.random.rand(20, 5), 4)

np.save("data.npy", data)
np.savetxt("data.csv", data, delimiter=",", fmt="%.4f")

loaded_npy = np.load("data.npy")
loaded_csv = np.loadtxt("data.csv", delimiter=",")

print("npy matches:", np.allclose(data, loaded_npy))
print("csv matches:", np.allclose(data, loaded_csv))

print("data.npy size (bytes):", os.path.getsize("data.npy"))
print("data.csv size (bytes):", os.path.getsize("data.csv"))

with open("data.csv", "r") as f:
    print("First line of CSV:", f.readline().strip())

os.remove("data.npy")
os.remove("data.csv")
