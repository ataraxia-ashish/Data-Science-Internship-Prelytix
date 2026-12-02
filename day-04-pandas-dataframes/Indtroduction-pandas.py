# Importing pandas library
import pandas as pd 
import numpy as np

print(pd.__version__)

# Dataframe creation from dictionary 
df = {
    "Name":["Alice","Bob","Carol"],
    "Age":[25,30,27],
    "Score":[88.5,91.0,76.3]
}

print(df)
print(df.dtypes)