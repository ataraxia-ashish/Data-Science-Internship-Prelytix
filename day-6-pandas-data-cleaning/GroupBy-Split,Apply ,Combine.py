import pandas as pd, seaborn as sns
df = sns.load_dataset('titanic')

# Single groupby + single aggregation
print(df.groupby('pclass')['fare'].mean())
print(df.groupby('sex')['survived'].sum())

# Multiple aggregations on one column
print(df.groupby('pclass')['age'].agg(['mean','std','count','min','max']
))

# Multiple columns grouped
print(df.groupby(['pclass','sex'])['survived'].mean().unstack())

# agg dict — different function per column
result = df.groupby('pclass').agg(
    avg_age = ('age', 'mean'),
 total_fare = ('fare', 'sum'),
 survival_pct=('survived','mean'),
 passengers = ('survived','count')
)
print(result.round(2))


# Transform & Filter

import pandas as pd, seaborn as sns
df = sns.load_dataset('titanic').copy()


# transform — returns same-shape Series (no row collapse)
df['class_mean_fare'] = df.groupby('pclass')['fare'].transform('mean')
df['fare_vs_class'] = df['fare'] - df['class_mean_fare'] # deviation


# Z-score normalise within group
df['fare_z'] = df.groupby('pclass')['fare'].transform(
 lambda x: (x - x.mean()) / x.std())


# filter — keep only groups satisfying condition
big_groups = df.groupby('pclass').filter(lambda x: len(x) > 100)
print(big_groups['pclass'].value_counts())


# apply — most flexible (custom function per group)
def top_earners(group, n=3):
 return group.nlargest(n, 'fare')
top = df.groupby('pclass').apply(top_earners)
print(top[['pclass','who','fare']])