import pandas as pd, seaborn as sns
df = sns.load_dataset('titanic')

# Average fare by class and sex
pt = pd.pivot_table(df,
 values='fare', index='pclass', columns='sex',
 aggfunc='mean', margins=True)
print(pt.round(2))

# Survival rate with count fill
pt2 = pd.pivot_table(df,
 values='survived', index='pclass', columns='sex',
 aggfunc=['mean','count'])
print(pt2)

# Multiple values
pt3 = pd.pivot_table(df,
 values=['fare','age','survived'],
 index='pclass', aggfunc='mean')
print(pt3.round(2))

#crosstab
df = sns.load_dataset('titanic')
# Frequency count
ct = pd.crosstab(df['pclass'], df['survived'])
print(ct)
# Column percentages (how many in each class survived?)
ct_pct = pd.crosstab(df['pclass'], df['survived'],
                     normalize='index') * 100
print(ct_pct.round(1))
# Add margins
ct_m = pd.crosstab(df['sex'], df['survived'], margins=True)
print(ct_m)
# Three-way crosstab
ct3 = pd.crosstab([df['sex'],df['pclass']], df['survived'])
print(ct3)
