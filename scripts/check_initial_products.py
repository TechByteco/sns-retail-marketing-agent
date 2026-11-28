import json

with open('initial_products.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

print(f"initial_products.json has {len(items)} items")
for it in items:
    print(f"  {it.get('title')}: {it.get('image_url')}")
