import json
import re
from collections import Counter

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

def parse_store_title(title):
    t = str(title or '').strip()
    m = re.match(r'^(\d+(?:\.\d+)?\s*(?:G|GM|GMS|KG|KGS|ML|LTR|L|RS|N|NO|NOS|PC|PCS|PKT|PKTS|BOX|TAB|CAPS|M|INCH)?(?:\s*[*x+]\s*\d+(?:\.\d+)?\s*(?:G|ML|RS|N|PCS)?)?)\s+[RCrc]\s+(.+)$', t, re.IGNORECASE)
    if m:
        return m.group(1).strip(), re.sub(r'\s*\([RCrc]\)\s*$', '', m.group(2).strip()).strip()
    m2 = re.match(r'^R\s+(.+)$', t, re.IGNORECASE)
    if m2:
        return '', re.sub(r'\s*\([RCrc]\)\s*$', '', m2.group(1).strip()).strip()
    m3 = re.match(r'^(\d+(?:\.\d+)?\s*(?:G|GM|GMS|KG|KGS|ML|LTR|L|RS|N|PCS))\s+(.+)$', t, re.IGNORECASE)
    if m3:
        return m3.group(1).strip(), re.sub(r'\s*\([RCrc]\)\s*$', '', m3.group(2).strip()).strip()
    return '', re.sub(r'\s*\([RCrc]\)\s*$', '', t).strip()

# Run current naive keywords from product-images.html
def old_detect(title):
    t = title.lower()
    if any(k in t for k in ['tea', 'coffee', 'bru', 'nescafe', 'chai', 'avt', 'sunrise']): return 'Tea & Coffee'
    if any(k in t for k in ['rice', 'dhall', 'dhal', 'paruppu', 'gram', 'urad', 'chana', 'toor', 'moong', 'lentil', 'ponni']): return 'Rice & Dhall'
    if any(k in t for k in ['atta', 'flour', 'maida', 'rava', 'sooji', 'besan', 'wheat', 'mavu']): return 'Atta & Flours'
    if any(k in t for k in ['oil', 'ghee', 'sunflower', 'gingelly', 'dalda', 'vanaspati', 'butter', 'deepam']): return 'Cooking Oils & Ghee'
    if any(k in t for k in ['masala', 'chilli', 'chilly', 'turmeric', 'pepper', 'sambar', 'rasam', 'garam', 'aachi', 'sakthi', 'powder', 'salt', 'sugar', 'jeera', 'mustard']): return 'Spices & Masala'
    if any(k in t for k in ['milk', 'curd', 'paneer', 'cheese', 'arokya', 'amul', 'cavin', 'dairy']): return 'Dairy & Milk'
    if any(k in t for k in ['biscuit', 'cookie', 'rusk', 'marie', 'bourbon', 'britannia', 'parle', 'cake']): return 'Biscuits & Bakery'
    if any(k in t for k in ['snack', 'chips', 'lays', 'kurkure', 'mixture', 'murukku', 'dates', 'namkeen']): return 'Snacks & Namkeen'
    if any(k in t for k in ['maggi', 'noodle', 'pasta', 'vermicelli', 'semia', 'soup', 'yippee']): return 'Noodles & Instant Food'
    if any(k in t for k in ['shampoo', 'conditioner', 'hair oil', 'clinic plus', 'sunsilk', 'meera', 'vatika']): return 'Hair Care & Shampoos'
    if any(k in t for k in ['toothpaste', 'colgate', 'sensodyne', 'close up', 'brush', 'dabur red', 'pepsodent']): return 'Oral Care & Toothpastes'
    if any(k in t for k in ['soap', 'dettol', 'lifebuoy', 'hamam', 'medimix', 'body wash', 'lux', 'cinthol', 'santoor']): return 'Personal Care & Soaps'
    if any(k in t for k in ['surf', 'ariel', 'rin', 'tide', 'detergent', 'vim', 'harpic', 'lizol', 'cleaner', 'wash', 'dishwash', 'comfort', 'hit', 'good knight']): return 'Cleaning & Detergents'
    if any(k in t for k in ['coke', 'pepsi', 'sprite', 'juice', 'bovonto', 'drink', 'soda', 'maaza', 'frooti', 'beverage']): return 'Beverages & Soft Drinks'
    if any(k in t for k in ['agarbatti', 'camphor', 'dhoop', 'pooja', 'sambrani', 'incense', 'viboothi']): return 'Pooja Needs & Agarbatti'
    if any(k in t for k in ['pampers', 'baby', 'mamy poko', 'cerelac', 'diaper', 'huggies']): return 'Baby Care'
    if any(k in t for k in ['iodex', 'balm', 'vicks', 'bandage', 'tablet', 'zandu', 'amrutanjan', 'chyawanprash']): return 'Health & Wellness'
    return 'General Grocery & Staples'

unmatched = []
counts = Counter()
for p in prods:
    c = old_detect(p['title'])
    counts[c] += 1
    if c == 'General Grocery & Staples':
        _, name = parse_store_title(p['title'])
        unmatched.append((p['id'], p['title'], name))

print("Old categorization counts:")
for c, n in counts.most_common():
    print(f"  {n:5d} -> {c}")

print(f"\nSample 120 items currently dumped in General Grocery & Staples (out of {len(unmatched)}):")
step = max(1, len(unmatched) // 120)
for item in unmatched[::step][:120]:
    print(f"  [{item[0]}] {item[1]}  ==>  {item[2]}")
