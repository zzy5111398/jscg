import pandas as pd

xls = pd.ExcelFile(r'd:\Downloads\1754622929831036417.xlsx')
sheets = xls.sheet_names

for sheet_name in sheets[:3]:
    df = pd.read_excel(xls, sheet_name=sheet_name)
    print(f'\n=== {sheet_name} ===')
    print(f'总行数: {len(df)}')
    print(f'列名: {df.columns.tolist()}')
    print('\n前15行数据:')
    for i in range(min(15, len(df))):
        row = df.iloc[i]
        brand = row.get('品牌', '')
        name = row.get('商品名称', '')
        config = row.get('详细配置', '')
        price = row.get('投标价', '')
        print(f'{i+1}. 品牌:{brand} 商品:{name} 配置:{str(config)[:50]}... 价格:{price}')