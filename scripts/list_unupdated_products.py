import json
import os
import re
import csv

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

def clean_search_name(title):
    t = str(title or '').strip()
    t = re.sub(r'\s*\([RCrc]\)\s*', ' ', t)
    t = re.sub(r'^R\s+', '', t, flags=re.IGNORECASE)
    t = re.sub(r'^(\d+(?:\.\d+)?\s*(?:G|KG|ML|LTR|L|RS|N|PCS|GM|GMS)\s+)R\s+', r'\1', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+R\s+', ' ', t, flags=re.IGNORECASE)
    t = re.sub(r'\bPara\b', 'Parachute', t, flags=re.IGNORECASE)
    t = re.sub(r'\bHim\b', 'Himalaya', t, flags=re.IGNORECASE)
    t = re.sub(r'\bBrintannia\b', 'Britannia', t, flags=re.IGNORECASE)
    t = re.sub(r'\bColgata\b', 'Colgate', t, flags=re.IGNORECASE)
    t = re.sub(r'\bHorllics\b', 'Horlicks', t, flags=re.IGNORECASE)
    t = re.sub(r'\bAashirvad\b', 'Aashirvaad', t, flags=re.IGNORECASE)
    t = re.sub(r'\bGk\b', '', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

user_updated = []
unupdated = []
blacklisted = []

for p in prods:
    if is_blacklisted(p):
        blacklisted.append(p)
        continue
    u = str(p.get('image_url') or '').strip()
    is_local_custom = (not u.startswith('http')) and ('images/products/' in u or 'uploads/' in u) and (
        os.path.exists(u.lstrip('/')) or os.path.exists(os.path.join('public', u.lstrip('/')))
    )
    if is_local_custom or p.get('isUserUpdated') or p.get('image_source') == 'user_updated':
        user_updated.append(p)
    else:
        unupdated.append({
            'id': p.get('id'),
            'barcode': p.get('barcode') or '',
            'title': p.get('title') or '',
            'search_query': clean_search_name(p.get('title')),
            'current_image_url': u
        })

with open('scripts/unupdated_products_list.json', 'w', encoding='utf-8') as f:
    json.dump(unupdated, f, indent=2, ensure_ascii=False)

with open('scripts/unupdated_products_list.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['id', 'barcode', 'title', 'search_query', 'current_image_url'])
    w.writeheader()
    w.writerows(unupdated)

print(f"Total catalog items: {len(prods)}")
print(f"Blacklisted (excluded in Studio): {len(blacklisted)}")
print(f"User Updated (UNTOUCHED): {len(user_updated)}")
print(f"Unupdated (to search & auto-update): {len(unupdated)}")
print(f"Unique search queries: {len(set(x['search_query'] for x in unupdated))}")
