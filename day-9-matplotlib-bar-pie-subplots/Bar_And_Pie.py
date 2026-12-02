import matplotlib.pyplot as plt

# Bar Chart
categories = ["Apples", "Bananas", "Cherries"]
counts = [40, 25, 15]

plt.bar(categories, counts, color=["red", "yellow", "darkred"])
plt.title("Fruit Inventory")
plt.xlabel("Fruit")
plt.ylabel("Count")
plt.show()

# Pie Chart
plt.pie(counts, labels=categories, autopct="%1.1f%%", explode=[0.1, 0, 0])
plt.title("Fruit Share")
plt.show()
