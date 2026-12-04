import json
import os
import re

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    cat = json.load(f)
cat_by_id = {str(p['id']): p for p in cat}

prod_files = sorted(f for f in os.listdir('images/products') if f.startswith('prod_'))
for pf in prod_files:
    m = re.match(r'prod_(\d+)_', pf)
    if m:
        pid = m.group(1)
        p = cat_by_id.get(pid)
        cur_img = p.get('image_url') if p else 'MISSING_ID'
        title = p.get('title') if p else 'N/A'
        if cur_img != f'images/products/{pf}':
            print(f'Unlinked file {pf} -> ID {pid} ({title}) currently has: {cur_img}')
