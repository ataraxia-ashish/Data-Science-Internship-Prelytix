import pandas as pd, numpy as np , seaborn as sns
# Creating dataframe from dictionary and list
df = pd.DataFrame({
    "Name":["Alice","Bob"],
    "Age":[25,30],
    "Score":[88.5,91.0]
    })

# Creating dataframe from array
arr = np.random.randint(50,100,(5,3))
df2 = pd.DataFrame(arr, columns=["Math","Sci","Eng"])

# Creating dataframe from list of dictionary
rows = [{"id":1,"val":"a"},{"id":2,"val":"b"}]
df3 = pd.DataFrame(rows)


# From CSV (most common in practice)
# df = pd.read_csv("data.csv")
# df = pd.read_excel("data.xlsx", sheet_name="Sheet1")

# Loading titanic dataset
df = sns.load_dataset('titanic')

# Inspection Functions
print(df.shape) 
print(df.ndim) 
print(df.columns.tolist()) 
print(df.dtypes) 
print(df.info()) 
print(df.describe()) 
print(df.describe(include='object')) 
print(df.head(5)) 
print(df.tail(3)) 
print(df['survived'].value_counts())
print(df['pclass'].nunique()) 
