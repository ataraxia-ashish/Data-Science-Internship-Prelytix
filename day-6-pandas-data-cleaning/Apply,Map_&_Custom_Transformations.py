import pandas as pd, numpy as np, seaborn as sns
df = sns.load_dataset('titanic').copy()
# map — Series element-wise (dict replacement)
df['sex_code'] = df['sex'].map({'male':0,'female':1})
# apply — Series, custom function
df['age_sq'] = df['age'].apply(lambda x: x**2 if pd.notna(x) else
np.nan)
# apply — DataFrame row-wise (axis=1)
def classify(row):
 if row['survived']==1 and row['age'] < 18:
    return 'Saved Child'
 elif row['survived']==1:
    return 'Saved Adult'
 else:
    return 'Not Saved'
df['status'] = df.apply(classify, axis=1)
print(df['status'].value_counts())

# applymap (deprecated in newer pandas: use map instead)
nums = df.select_dtypes('number')
rounded = nums.applymap(lambda x: round(x,1) if pd.notna(x) else x)
# pd.cut — binning
df['fare_band'] = pd.cut(df['fare'],
 bins=[0,10,50,200,600],
 labels=['Budget','Economy','Premium','Luxury'])