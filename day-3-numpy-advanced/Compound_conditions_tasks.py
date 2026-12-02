import numpy as np

data = np.array([15, 42, -3, 87, -12, 55, 0, 33])

# a. positive and below 50
a = (data > 0) & (data < 50)
print(data[np.where(a)])

# b. negative or above 80
b = (data < 0) | (data > 80)
print(data[np.where(b)])

# c. all values except 0, using ~
c = data == 0
print(data[np.where(~c)])

# d. whether any value is negative and whether all values are positive
print(np.any(data < 0))
print(np.all(data > 0))

# e. positions of values above 40 using np.nonzero
e = data > 40
print(np.nonzero(e))

# f. data[(data > 0) and (data < 50)]
# Error : "and" works on a single True/False value, not a whole array of True/False values