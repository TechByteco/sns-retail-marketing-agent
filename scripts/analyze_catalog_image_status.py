import json
import os
from collections import Counter

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

url_counts = Counter(p.get('image_url') or '' for p in prods)

local_real = []
unique_non_local = []
shared_openfood = []
shared_imimg = []
shared_unsplash = []
other_shared = []
empty = []

for p in prods:
    u = p.get('image_url') or ''
    if not u:
        empty.append(p)
    elif not u.startswith('http') and ('images/products/' in u or 'uploads/' in u):
        local_real.append(p)
    elif url_counts[u] == 1:
        unique_non_local.append(p)
    elif 'unsplash.com' in u:
        shared_unsplash.append(p)
    elif 'imimg.com' in u:
        shared_imimg.append(p)
    elif 'openfoodfacts.org' in u or 'openbeautyfacts.org' in u or 'openproductsfacts.org' in u:
        shared_openfood.append(p)
    else:
        other_shared.append(p)

print(f"Total products: {len(prods)}")
print(f"1. Local real product files (images/products/...): {len(local_real)}")
print(f"2. Unique URL (count==1): {len(unique_non_local)}")
print(f"3. Shared OpenFoodFacts/BeautyFacts URLs: {len(shared_openfood)} (unique URLs: {len(set(p['image_url'] for p in shared_openfood))})")
print(f"4. Shared IndiaMART (5.imimg.com - BLOCKED 403): {len(shared_imimg)} (unique URLs: {len(set(p['image_url'] for p in shared_imimg))})")
print(f"5. Shared Unsplash generic: {len(shared_unsplash)} (unique URLs: {len(set(p['image_url'] for p in shared_unsplash))})")
print(f"6. Other shared URLs: {len(other_shared)} (unique URLs: {len(set(p['image_url'] for p in other_shared))})")
print(f"7. Empty: {len(empty)}")

print("\n--- Breakdown of Shared URLs with small counts (2..5) vs large counts (>5) ---")
small_shared = [p for p in prods if 2 <= url_counts[p.get('image_url') or ''] <= 5 and (p.get('image_url') or '').startswith('http')]
large_shared = [p for p in prods if url_counts[p.get('image_url') or ''] > 5 and (p.get('image_url') or '').startswith('http')]
print(f"Small shared (2-5 products sharing variant packshot): {len(small_shared)} across {len(set(p['image_url'] for p in small_shared))} URLs")
print(f"Large shared (>5 products sharing generic image): {len(large_shared)} across {len(set(p['image_url'] for p in large_shared))} URLs")

print("\n--- Check other_shared URLs ---")
for u, c in Counter(p['image_url'] for p in other_shared).most_common(20):
    print(f"  {c:4d} -> {u}")

print("\n--- Check unique_non_local URLs ---")
for p in unique_non_local[:20]:
    print(f"  {p['id']} {p['title']} -> {p['image_url']}")
