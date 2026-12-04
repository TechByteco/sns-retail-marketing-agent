import json
import re
from collections import Counter

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

with open('admin.html', 'r', encoding='utf-8') as f:
    adm = f.read()

fallback_urls = set(re.findall(r'https://images\.openfoodfacts\.org/[^\'\"\s;]+', adm))
print('Fallback OpenFoodFacts URLs used in admin.html:', len(fallback_urls))
in_cat_fallback = sum(1 for p in prods if (p.get('image_url') or '') in fallback_urls)
print('Products in catalog using those exact fallback URLs:', in_cat_fallback)

non_fallback_http = [
    p for p in prods
    if (p.get('image_url') or '').startswith('http')
    and (p.get('image_url') or '') not in fallback_urls
    and 'imimg.com' not in (p.get('image_url') or '')
    and 'unsplash.com' not in (p.get('image_url') or '')
]
print('Non-fallback, non-imimg, non-unsplash HTTP URLs count:', len(non_fallback_http))
for u, c in Counter(p['image_url'] for p in non_fallback_http).most_common(40):
    sample_titles = [p['title'] for p in non_fallback_http if p['image_url'] == u][:3]
    print(f'  {c:4d} -> {u} | samples: {sample_titles}')
