import json
import os

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    cat = json.load(f)
with open('rani_products.json', 'r', encoding='utf-8') as f:
    rani = json.load(f)

cat_map = {str(p['id']): p.get('image_url') for p in cat}
rani_map = {str(p['id']): p.get('image_url') for p in rani}

print("products_catalog len:", len(cat), "rani_products len:", len(rani))
diffs = []
for pid, u1 in cat_map.items():
    u2 = rani_map.get(pid)
    if u1 != u2:
        diffs.append((pid, u1, u2))
print("Diffs between products_catalog.json and rani_products.json:", len(diffs))
for d in diffs[:10]:
    print(" ", d)

# Check pre_model
if os.path.exists('pre_model/products_catalog.json'):
    with open('pre_model/products_catalog.json', 'r', encoding='utf-8') as f:
        pre = json.load(f)
    pre_local = [p for p in pre if not (p.get('image_url') or '').startswith('http')]
    print("pre_model local images:", len(pre_local))
    pre_only = set(str(p['id']) for p in pre_local) - set(str(p['id']) for p in cat if not (p.get('image_url') or '').startswith('http'))
    print("Local images in pre_model NOT in catalog:", pre_only)

# Also check which files exist in images/products/
all_files = sorted(os.listdir('images/products'))
print("Total files in images/products/:", len(all_files))
prod_files = [f for f in all_files if f.startswith('prod_')]
other_files = [f for f in all_files if not f.startswith('prod_')]
print("  prod_* files:", len(prod_files))
print("  non-prod_* files (double-sided packshots):", len(other_files))
