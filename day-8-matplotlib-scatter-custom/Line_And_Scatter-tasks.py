import matplotlib.pyplot as plt
import numpy as np

"""
Task 1: Create a line plot showing the squares of numbers from 1 to 10.
Make the line dashed and green.
"""
x = np.arange(1, 11)
y = x ** 2
plt.plot(x, y, color="green", linestyle="--")
plt.title("Squares from 1 to 10")
plt.xlabel("Number")
plt.ylabel("Square")
plt.show()

"""
Task 2: Plot two lines on the same graph: y=x^2 and y=x^3.
Add a legend to distinguish them.
"""
plt.plot(x, x ** 2, color="blue", label="y = x^2")
plt.plot(x, x ** 3, color="orange", label="y = x^3")
plt.title("Squares vs Cubes")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

"""
Task 3: Create a scatter plot of height vs weight using dummy data.
Color the points purple and use triangles as markers.
"""
height = [150, 156, 162, 168, 172, 176, 180, 185]
weight = [48, 52, 58, 63, 68, 72, 77, 82]

plt.scatter(height, weight, color="purple", marker="^", s=70, alpha=0.8)
plt.title("Height vs Weight")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.show()
