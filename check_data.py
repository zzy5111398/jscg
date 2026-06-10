import json

with open(r'd:\Projects\jscg\data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f'商品总数: {len(data)}')
print('前3个商品:')
for i, item in enumerate(data[:3]):
    print(f'{i+1}. {item.get("商品名称", "未知")} - {item.get("品牌", "无品牌")}')