import pandas as pd
import json

numeric_fields = ['核心数', '主频（GHZ）', '内存容量', '固态硬盘容量', '机械硬盘容量', 
                  '电池容量(kWh)', '屏幕尺寸', '产品重量（KG)']

def parse_config(config_str):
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
                
                if key in numeric_fields:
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

xls = pd.ExcelFile(r'd:\Downloads\1754622929831036417.xlsx')
sheets = xls.sheet_names

print(f'服务器文件工作表数量: {len(sheets)}')
print('工作表列表:')
for i, sheet in enumerate(sheets):
    print(f'{i+1}. {sheet}')

server_data = []
for sheet_name in sheets:
    df = pd.read_excel(xls, sheet_name=sheet_name)
    
    if '商品名称' not in df.columns:
        print(f'  跳过 {sheet_name}：没有商品名称列')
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
            config = parse_config(config_str)
            
            server_data.append({
                '品牌': current_brand,
                '商品名称': name,
                '详细配置': config,
                '投标价': str(row.get('投标价', '')),
                '品目': '服务器'
            })

print(f'服务器商品数: {len(server_data)}')

with open(r'd:\Projects\jscg\data.json', 'r', encoding='utf-8') as f:
    existing_data = json.load(f)

combined_data = existing_data + server_data

print(f'合并后总商品数: {len(combined_data)}')

with open(r'd:\Projects\jscg\data.json', 'w', encoding='utf-8') as f:
    json.dump(combined_data, f, ensure_ascii=False)

print('数据已导出到 data.json')