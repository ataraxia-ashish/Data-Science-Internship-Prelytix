import matplotlib.pyplot as plt
import numpy as np

# Basic scatter plot
x_scatter = np.random.rand(50) * 10
y_scatter = np.random.rand(50) * 10

plt.scatter(x_scatter, y_scatter, color="red", marker="x", s=50, label="Random Points")
plt.title("Basic Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()
