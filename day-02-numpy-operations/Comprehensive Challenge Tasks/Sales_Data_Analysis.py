import numpy as np

sales = np.random.randint(100, 1000, size=(12, 4))
print(sales)

# a. best-selling month overall (0-indexed month)
monthly_totals = sales.sum(axis=1)
best_month = np.argmax(monthly_totals)
print(best_month)

# b. worst product by total annual sales (0-indexed product)
product_totals = sales.sum(axis=0)
worst_product = np.argmin(product_totals)
print(worst_product)

# c. months where ALL products exceeded 500 units
all_above_500 = np.all(sales > 500, axis=1)
months_above_500 = np.where(all_above_500)[0]
print(months_above_500)