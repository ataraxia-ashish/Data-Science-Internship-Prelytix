import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Normal distribution histogram using matplotlib
data = np.random.randn(1000)
plt.hist(data, bins=30, edgecolor="black", color="skyblue")
plt.title("Data Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()

# Working with pandas: plotting histogram directly from a Series
s = pd.Series(np.random.randint(18, 65, size=100))
s.plot(kind="hist", bins=10, color="orange", edgecolor="black")
plt.title("Age Distribution (Pandas)")
plt.xlabel("Age")
plt.show()
