import pandas as pd, seaborn as sns,numpy as np
df = sns.load_dataset('titanic')

# Single column's values
ages = df['age']
print(type(ages)) 

# Multiple columns's values
subset = df[['age','fare','survived']]
print(subset.head())

df = pd.DataFrame(np.arange(12).reshape(4,3),
 index=['a','b','c','d'],
 columns=['X','Y','Z'])

# .loc — label based
print(df.loc['b', 'Y']) # 4
print(df.loc['a':'c', 'X':'Y']) # slice

# .iloc — integer based
print(df.iloc[1, 1]) # 4
print(df.iloc[0:3, 0:2]) # slice

# at / iat — fast single value access
print(df.at['b','Y']) # 4
print(df.iat[1,1]) # 4

df = sns.load_dataset('titanic')

# Single condition
adults = df[df['age'] > 18]

# Multiple — use & |, NOT 'and'/'or'
survived_female = df[(df['survived']==1) & (df['sex']=='female')]

# .query — SQL-like (clean and readable)
rich = df.query('fare > 100 and pclass == 1')

# isin — match list of values
top_classes = df[df['pclass'].isin([1,2])]

# between
mid_age = df[df['age'].between(20,40)]

# ~ (not / inverse)
not_male = df[~(df['sex']=='male')]