import pandas as pd, seaborn as sns, numpy as np
df = sns.load_dataset('titanic')

# Detect
print(df.isnull().sum())
print(df.isnull().sum() / len(df) * 100) # % missing

# Drop rows with ANY null
clean = df.dropna()

# Drop rows null in specific column
df2 = df.dropna(subset=['age','embarked'])

# Fill with statistics
df['age'] = df['age'].fillna(df['age'].median())
df['embarked'] = df['embarked'].fillna(df['embarked'].mode()[0])

# Fill with constant
df['deck'] = df['deck'].fillna('Unknown')

# Time series fill
ts = pd.DataFrame({'val':[1, np.nan, np.nan, 4]})
print(ts.fillna(method='ffill')) # forward fill
print(ts.fillna(method='bfill')) # backward fill

# interpolate
print(ts.interpolate()) # linear interpolation
