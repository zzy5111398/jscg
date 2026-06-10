import json

with open(r'd:\Projects\jscg\data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

brand_counts = {}
for item in data:
    brand = item.get('品牌', '')
    if brand:
        if brand not in brand_counts:
            brand_counts[brand] = 0
        brand_counts[brand] += 1

print('各品牌商品数量:')
for brand, count in sorted(brand_counts.items()):
    print(f'{brand}: {count} 个')

print(f'\n软通华方品牌的商品列表:')
softcom_items = [item for item in data if item.get('品牌') == '软通华方']
for i, item in enumerate(softcom_items):
    print(f'{i+1}. {item["商品名称"]} - ¥{item["投标价"]}')