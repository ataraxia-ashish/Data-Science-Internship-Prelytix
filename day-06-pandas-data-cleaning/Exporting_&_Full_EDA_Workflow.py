import pandas as pd
df = pd.DataFrame({'A':[1,2,3],'B':['x','y','z'],'C':[1.1,2.2,3.3]})

# CSV
df.to_csv('output.csv', index=False)


# Excel (pip install openpyxl)
df.to_excel('output.xlsx', sheet_name='Results', index=False)


# JSON
df.to_json('output.json', orient='records', indent=2)

# Parquet (pip install pyarrow) — fastest for large data
df.to_parquet('output.parquet', index=False)

# Verify round-trip
df2 = pd.read_csv('output.csv')
print(df.equals(df2)) # True

# Export multiple sheets to Excel
with pd.ExcelWriter('multi_sheet.xlsx') as writer:
 df.to_excel(writer, sheet_name='Data', index=False)
 df.describe().to_excel(writer, sheet_name='Stats')
