import matplotlib.pyplot as plt
import numpy as np

"""
Task 1: Create a horizontal bar chart (plt.barh) showing population of 5 different countries.
"""
countries = ["India", "USA", "Brazil", "Japan", "Germany"]
population = [1440, 336, 216, 124, 84]

plt.barh(countries, population, color="steelblue")
plt.title("Population of 5 Countries (in Millions)")
plt.xlabel("Population")
plt.ylabel("Country")
plt.show()

"""
Task 2: Create a pie chart showing your daily time allocation (sleep, work, study, leisure).
Explode the 'study' slice.
"""
labels = ["Sleep", "Work", "Study", "Leisure"]
hours = [8, 6, 4, 6]
explode = [0, 0, 0.15, 0]

plt.pie(hours, labels=labels, autopct="%1.1f%%", explode=explode)
plt.title("Daily Time Allocation")
plt.show()

"""
Task 3: Take your line plot of squares from 1 to 10 and add a title, x/y labels,
a grid, and set x-axis limits from 0 to 12.
"""
x = np.arange(1, 11)
y = x ** 2
plt.plot(x, y, color="green", linestyle="--")
plt.title("Squares of Numbers 1 to 10")
plt.xlabel("Number")
plt.ylabel("Square")
plt.xlim(0, 12)
plt.grid(True)
plt.show()

"""
Task 4 & 5: Create a 2x2 subplot grid (line, scatter, bar, histogram),
add titles to each, and save as a high-resolution JPG image.
"""
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot([1, 2, 3, 4], [2, 4, 6, 8], color="blue")
axes[0, 0].set_title("Line Plot")

axes[0, 1].scatter([1, 2, 3, 4], [5, 3, 6, 2], color="red")
axes[0, 1].set_title("Scatter Plot")

axes[1, 0].bar(["A", "B", "C"], [10, 25, 15], color="green")
axes[1, 0].set_title("Bar Chart")

axes[1, 1].hist([12, 15, 15, 18, 20, 22, 22, 25, 30], bins=5, color="purple", edgecolor="black")
axes[1, 1].set_title("Histogram")

plt.tight_layout()
plt.savefig("subplots_2x2.jpg", dpi=300)
plt.show()
