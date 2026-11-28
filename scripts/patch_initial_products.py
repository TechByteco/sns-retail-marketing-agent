import json
import re

with open('initial_products.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

imimg_count = 0
for it in items:
    url = it.get('image_url', '')
    if 'imimg.com' in url:
        imimg_count += 1
        title_lower = (it.get('title') or '').lower()
        if 'rice' in title_lower or 'arisi' in title_lower:
            it['image_url'] = '/images/deals/rice.jpg'
        elif 'dhall' in title_lower or 'dal' in title_lower or 'uluthu' in title_lower:
            it['image_url'] = '/images/deals/pulses.jpg'
        elif 'ghee' in title_lower or 'milk' in title_lower or 'dairy' in title_lower:
            it['image_url'] = '/images/deals/dairy.jpg'
        elif 'tea' in title_lower or 'coffee' in title_lower:
            it['image_url'] = '/images/brands/bru.webp'
        elif 'soap' in title_lower or 'cinthol' in title_lower or 'santoor' in title_lower or 'shikakai' in title_lower or 'sandal' in title_lower:
            it['image_url'] = '/images/brands/surfexcel.jpg'
        elif 'oil' in title_lower:
            it['image_url'] = '/images/deals/pulses.jpg'
        else:
            it['image_url'] = '/images/deals/pulses.jpg'

print(f"Updated {imimg_count} products in initial_products.json")

with open('initial_products.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, indent=2)

with open('public/initial_products.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, indent=2)

print("Saved initial_products.json and public/initial_products.json")

# Now update store.html inline INITIAL_PRODUCTS
with open('store.html', 'r', encoding='utf-8') as f:
    store_content = f.read()

# Replace inline INITIAL_PRODUCTS JSON
init_prod_str = json.dumps(items)
# Find const INITIAL_PRODUCTS = ... ;
pattern = r'const INITIAL_PRODUCTS = \(typeof window !== \'undefined\' && window\.__INITIAL_PRODUCTS__\) \? window\.__INITIAL_PRODUCTS__ : (\[[\s\S]*?\]);'
m = re.search(pattern, store_content)
if m:
    store_content = store_content[:m.start(1)] + init_prod_str + store_content[m.end(1):]
    with open('store.html', 'w', encoding='utf-8') as f:
        f.write(store_content)
    print("Updated inline INITIAL_PRODUCTS in store.html")
else:
    print("Warning: regex for inline INITIAL_PRODUCTS did not match")

print(f"Remaining imimg.com in store.html: {store_content.count('imimg.com')}")
assert store_content.count('imimg.com') == 0, "store.html still contains imimg.com"
