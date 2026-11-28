import re
import os

with open('store.html', 'r', encoding='utf-8') as f:
    content = f.read()

print('=== Searching for brand cards ===')
brand_cards = re.findall(r'<div class="brand-card-item"[^>]*>(.*?)</div>', content, re.DOTALL)
print(f'Found {len(brand_cards)} brand cards')
for b in brand_cards:
    img_match = re.search(r'<img[^>]+src=[\'"]([^\'"]+)[\'"][^>]*>', b)
    name_match = re.search(r'<span>([^<]+)</span>', b)
    onerror_match = re.search(r'onerror=[\'"]([^\'"]+)[\'"]', b)
    
    name = name_match.group(1) if name_match else 'Unknown'
    src = img_match.group(1) if img_match else 'None'
    onerror = onerror_match.group(1) if onerror_match else 'None'
    print(f'Brand: {name}')
    print(f'  src: {src}')
    print(f'  onerror: {onerror[:60]}...')

print('\n=== Searching for deal cards & images with imimg, openfoodfacts, or hero ===')
img_tags = re.findall(r'<img[^>]+>', content)
for tag in img_tags:
    if any(k in tag.lower() for k in ['imimg', 'openfoodfacts', 'dairy', 'rice', 'dhall', 'deal', 'hero']):
        print(tag)
