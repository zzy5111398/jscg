import pandas as pd
import json

numeric_fields_laptop = ['核心数', '主频（GHZ）', '内存容量', '固态硬盘容量', '机械硬盘容量', 
                         '电池容量(kWh)', '屏幕尺寸', '产品重量（KG)']

def parse_laptop_config(config_str):
    if not config_str:
        return {}
    
    config_dict = {}
    items = config_str.split(',')
    
    for item in items:
        item = item.strip()
        if '：' in item:
            parts = item.split('：', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                value = parts[1].strip()
                
                if key in numeric_fields_laptop:
                    if value == '无':
                        config_dict[key] = 0
                        continue
                    
                    num_str = ''
                    unit = ''
                    for char in value:
                        if char.isdigit() or char == '.':
                            num_str += char
                        else:
                            unit += char
                    
                    if num_str:
                        if '.' in num_str:
                            num_val = float(num_str)
                        else:
                            num_val = int(num_str)
                        
                        if 'TB' in unit or 'tb' in unit:
                            num_val = int(num_val * 1024)
                        
                        config_dict[key] = num_val
                    else:
                        config_dict[key] = value
                else:
                    config_dict[key] = value
    
    return config_dict

def parse_server_config(config_str):
    if not config_str:
        return {}
    
    config_dict = {}
    items = config_str.split(',')
    
    for item in items:
        item = item.strip()
        if '：' in item:
            parts = item.split('：', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                value = parts[1].strip()
                config_dict[key] = value
    
    return config_dict

def clean_price(price):
    price = str(price).strip()
    if price.startswith('¥'):
        price = price[1:]
    price = price.replace(',', '')
    return price

def extract_laptop_data(xls_path):
    xls = pd.ExcelFile(xls_path)
    sheets = xls.sheet_names
    
    all_data = []
    for sheet_name in sheets:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        
        if '商品名称' not in df.columns:
            continue
        
        df = df.fillna('')
        current_brand = ''
        
        for i, row in df.iterrows():
            name = str(row.get('商品名称', '')).strip()
            brand = str(row.get('品牌', '')).strip()
            
            if brand:
                current_brand = brand
            
            if name == '地区':
                break
            
            if name and name != '商品名称' and not name.startswith('南京市'):
                config_str = str(row.get('详细配置', ''))
                config = parse_laptop_config(config_str)
                
                all_data.append({
                    '品牌': current_brand,
                    '商品名称': name,
                    '详细配置': config,
                    '投标价': clean_price(row.get('投标价', ''))
                })
    
    return all_data

def extract_server_data(xls_path):
    xls = pd.ExcelFile(xls_path)
    sheets = xls.sheet_names
    
    all_data = []
    for sheet_name in sheets:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        
        if '商品名称' not in df.columns:
            continue
        
        df = df.fillna('')
        current_brand = ''
        
        for i, row in df.iterrows():
            name = str(row.get('商品名称', '')).strip()
            brand = str(row.get('品牌', '')).strip()
            
            if brand:
                current_brand = brand
            
            if name == '服务区域':
                break
            
            if name and name != '商品名称' and name != '地区' and not name.startswith('南京市') and not name.startswith('江苏省'):
                config_str = str(row.get('详细配置', ''))
                config = parse_server_config(config_str)
                
                all_data.append({
                    '品牌': current_brand,
                    '商品名称': name,
                    '详细配置': config,
                    '投标价': clean_price(row.get('投标价', ''))
                })
    
    return all_data

laptop_data = extract_laptop_data(r'd:\Downloads\1777277422607050505.xlsx')
server_data = extract_server_data(r'd:\Downloads\1754622929831036417.xlsx')

final_data = {
    '便携式计算机': laptop_data,
    '服务器': server_data
}

print(f'便携式计算机: {len(laptop_data)}个')
print(f'服务器: {len(server_data)}个')

with open(r'd:\Projects\jscg\data.json', 'w', encoding='utf-8') as f:
    json.dump(final_data, f, ensure_ascii=False)

print('数据已导出到 data.json')