import pandas as pd
students = pd.DataFrame({
 'id': [1,2,3,4],
 'name':['Alice','Bob','Carol','Dave'],
 'dept':['CS','Math','CS','Phy'],
})
scores = pd.DataFrame({
 'id': [1,2,3,5],
 'score':[88,75,92,65],
})


inner = pd.merge(students, scores, on='id', how='inner') # 3 rows
left = pd.merge(students, scores, on='id', how='left') # 4 rows, Dave
right = pd.merge(students, scores, on='id', how='right') # 4 rows, id=5
outer = pd.merge(students, scores, on='id', how='outer') # 5 rows
print(left)

# Different column names
scores2 = scores.rename(columns={'id':'student_id'})
merged = pd.merge(students, scores2,
 left_on='id', right_on='student_id')


# pd.concat

df1 = pd.DataFrame({'A':[1,2],'B':['x','y']})
df2 = pd.DataFrame({'A':[3,4],'B':['z','w']})
df3 = pd.DataFrame({'C':[10,20],'D':[30,40]})

# Stack rows
vertical = pd.concat([df1,df2], ignore_index=True)
print(vertical)

# Stack columns
horizontal = pd.concat([df1,df3], axis=1)
print(horizontal)

# With keys (creates MultiIndex)
labeled = pd.concat([df1,df2], keys=['batch1','batch2'])
print(labeled)
print(labeled.loc['batch1'])
