import json

with open(r'd:\Projects\jscg\data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

servers = data['服务器']
apple_servers = [x for x in servers if x['品牌'] == '苹果']

print(f'服务器总数: {len(servers)}')
print(f'苹果服务器: {len(apple_servers)}')

for i, x in enumerate(apple_servers):
    print(f'{i+1}. {x["商品名称"]} - ¥{x["投标价"]}')
    print(f'   配置: {x["详细配置"]}')