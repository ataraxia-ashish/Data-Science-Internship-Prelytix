import pandas as pd
# Creating pandas series from list 
s = pd.Series([10, 20, 30, 40])
print(s)

# User defined indexs
marks = pd.Series([88,75,92,60], index=['Math','Sci','Eng','Hist'])
print(marks['Math']) 
print(marks[marks > 80]) 


# Creating pandas series from dictionary 
d = pd.Series({
        'a':1,
        'b':2,
        'c':3
        })


# Arithmetic aligns by index
s1 = pd.Series([1,2,3], index=['a','b','c'])
s2 = pd.Series([10,20,30], index=['b','c','d'])

print(s1 + s2) # a:NaN b:22 c:33 d:NaN

# Useful attributes
print(marks.values) # Prints values
print(marks.index) # Prints Index values
print(marks.dtype) # Prints data type