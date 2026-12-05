import json
import os
import re
from collections import Counter

from categorize_products_audit import classify_product, parse_store_title

def is_blacklisted(p):
    if not p:
        return True
    t = str(p.get('title') or '').lower().strip()
    u = str(p.get('unit') or '').lower().strip()
    pid = str(p.get('id') or '')
    if pid in ('25121', '25122', '25133'):
        return True
    if ('bharath' in t or 'bharat' in t) and ('65' in u or '65' in t):
        return True
    if t == 'r bharath' or t.startswith('r bharath ') or t == 'r bharat' or t.startswith('r bharat '):
        return True
    if 'r bharat ponni' in t or 'r bharathi brand rubber' in t:
        return True
    if '65kg' in u and ('bharat' in t or 'bharath' in t):
        return True
    return False

def apply_categories_to_list(items, label):
    auto_cat_count = 0
    user_untouched_count = 0
    cat_dist = Counter()

    for p in items:
        if is_blacklisted(p):
            continue
        is_user = bool(p.get('isUserUpdated') or p.get('image_source') == 'user_updated')
        qty, parsed_name = parse_store_title(p.get('title'))

        if is_user:
            # Leave user-updated products' images completely untouched; only populate category if absent
            if not p.get('category'):
                p['category'] = classify_product(p.get('title'))
            if parsed_name and not p.get('parsed_name'):
                p['parsed_name'] = parsed_name
            user_untouched_count += 1
        else:
            cat = classify_product(p.get('title'))
            p['category'] = cat
            if parsed_name:
                p['parsed_name'] = parsed_name
            if qty:
                p['pack_size'] = qty
            if isinstance(p.get('canonical_record'), dict):
                p['canonical_record']['category'] = cat
            auto_cat_count += 1

        cat_dist[p['category']] += 1

    print(f"{label}: total={len(items)} | user_untouched={user_untouched_count} | auto_categorized={auto_cat_count}")
    return cat_dist

for fn in ['products_catalog.json', 'rani_products.json', 'initial_products.json']:
    with open(fn, 'r', encoding='utf-8') as f:
        data = json.load(f)
    dist = apply_categories_to_list(data, fn)
    with open(fn, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    if fn == 'products_catalog.json':
        with open('scripts/category_distribution_report.json', 'w', encoding='utf-8') as rf:
            json.dump(dict(dist.most_common()), rf, indent=2)

# Update initial_products.js
with open('initial_products.js', 'r', encoding='utf-8') as f:
    ijs_raw = f.read()
m_js = re.match(r'^(\s*window\.__INITIAL_PRODUCTS__\s*=\s*)(\[.*\])(\s*;?\s*)$', ijs_raw, re.DOTALL)
if m_js:
    ijs_list = json.loads(m_js.group(2))
    apply_categories_to_list(ijs_list, 'initial_products.js')
    with open('initial_products.js', 'w', encoding='utf-8') as f:
        f.write(m_js.group(1) + json.dumps(ijs_list, ensure_ascii=False) + ';')

# Also update inline INITIAL_PRODUCTS in store.html
with open('initial_products.json', 'r', encoding='utf-8') as f:
    init_data = json.load(f)
with open('store.html', 'r', encoding='utf-8') as f:
    store_html = f.read()
init_str = json.dumps(init_data, ensure_ascii=False)
pattern = r"const INITIAL_PRODUCTS = \(typeof window !== 'undefined' && window\.__INITIAL_PRODUCTS__\) \? window\.__INITIAL_PRODUCTS__ : (\[[\s\S]*?\]);"
m_s = re.search(pattern, store_html)
if m_s:
    store_html = store_html[:m_s.start(1)] + init_str + store_html[m_s.end(1):]
    with open('store.html', 'w', encoding='utf-8') as f:
        f.write(store_html)
    print("Updated inline INITIAL_PRODUCTS in store.html")

print("Category bake complete!")
