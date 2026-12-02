import pandas as pd, seaborn as sns
df = sns.load_dataset('titanic')

# Single column — ascending (default)
print(df.sort_values('age').head())

# Descending
print(df.sort_values('fare', ascending=False).head())

# Multi-column sort (primary: pclass asc, secondary: age desc)
print(df.sort_values(['pclass', 'age'], ascending=[True,
False]).head(10))

# Sort index
df_shuffled = df.sample(frac=1, random_state=42)
print(df_shuffled.sort_index().head())

# nlargest / nsmallest — quick top-k
print(df.nlargest(5, 'fare')[['who','fare','pclass']])
print(df.nsmallest(5, 'age')[['who','age','pclass']])


# Ranking 

df = sns.load_dataset('titanic').copy()
# rank() — assigns ranks (1=lowest by default)
df['fare_rank'] = df['fare'].rank(ascending=False, method='dense')
print(df[['who','fare','fare_rank']].sort_values('fare_rank').head())
# method options:
# 'average' — tied values get average rank
# 'min' — tied values get minimum rank
# 'max' — tied values get maximum rank
# 'dense' — no gaps in rank numbers
# 'first' — first occurrence gets lower rank
# Percentile rank
df['fare_pct'] = df['fare'].rank(pct=True)
print(df[['fare','fare_pct']].head())