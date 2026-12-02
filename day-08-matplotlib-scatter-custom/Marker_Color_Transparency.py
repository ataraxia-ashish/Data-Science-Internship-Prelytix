import matplotlib.pyplot as plt
import numpy as np

# Customizing marker size, color & transparency (alpha)
x = np.arange(1, 11)
y = [12, 18, 15, 22, 28, 25, 32, 35, 30, 40]
sizes = [40, 80, 60, 120, 150, 100, 180, 200, 140, 240]

plt.scatter(x, y, s=sizes, c="teal", marker="o", alpha=0.6, edgecolors="black")
plt.title("Custom Marker Size, Color & Transparency")
plt.xlabel("Day")
plt.ylabel("Sales")
plt.show()
