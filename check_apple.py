import pandas as pd

xls = pd.ExcelFile(r'd:\Downloads\1754622929831036417.xlsx')
df = pd.read_excel(xls, sheet_name='苹果')

for i in range(len(df)):
    row = df.iloc[i]
    name = str(row.get('商品名称', '')).strip()
    config = str(row.get('详细配置', '')).strip()
    print(f'{i+1}. {name}')
    print(f'   配置: [{config}]')