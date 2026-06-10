import pandas as pd

xls = pd.ExcelFile(r'd:\Downloads\1754622929831036417.xlsx')

for sheet_name in ['Great Wall 长城', '苹果']:
    df = pd.read_excel(xls, sheet_name=sheet_name)
    print(f'\n=== {sheet_name} ===')
    print(f'总行数: {len(df)}')
    
    for i in range(min(30, len(df))):
        row = df.iloc[i]
        name = str(row.get('商品名称', '')).strip()
        price = str(row.get('投标价', '')).strip()
        print(f'{i+1}. 商品:{name[:30]} 价格:{price}')
        if name == '地区' or name == '委托代理商名称':
            print('   -> 供应商信息开始')
            break