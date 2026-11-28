import re

with open('store.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Check imimg.com matches
imimg_matches = re.findall(r'https?://[^\s\'"<>`]+imimg\.com[^\s\'"<>`]+', text)
print(f'Total imimg.com URLs found in store.html: {len(imimg_matches)}')
for url in set(imimg_matches):
    print('  ', url)

# 2. Check Deal Cards (Morning Milk & Dairy, Staples Rice & Dhall, Smart AI Cart)
deals_match = re.search(r'<!-- PROMOTIONAL DEALS & FLASH SALE SHOWCASE.*?<!-- BRANDS YOU LOVE', text, re.S)
if deals_match:
    print('\n=== Deal Cards Section ===')
    deal_block = deals_match.group(0)
    for img_tag in re.findall(r'<img[^>]+>', deal_block):
        print('  Tag:', img_tag)

# 3. Check Hero Banner
hero_match = re.search(r'<!-- HERO BANNER.*?<!-- PROMOTIONAL DEALS', text, re.S)
if hero_match:
    print('\n=== Hero Banner Section ===')
    hero_block = hero_match.group(0)
    for img_tag in re.findall(r'<img[^>]+>', hero_block):
        print('  Tag:', img_tag)

# 4. Check Brands You Love section
brands_match = re.search(r'<!-- BRANDS YOU LOVE.*?<!-- FLASH DEALS / CLEARANCE', text, re.S)
if not brands_match:
    brands_match = re.search(r'id="brands-section".*?</section>', text, re.S)

if brands_match:
    print('\n=== Brands You Love Section ===')
    brand_block = brands_match.group(0)
    cards = re.findall(r'<div class="brand-card-item"[^>]*>.*?</div>\s*</div>', brand_block, re.S)
    print(f'Total brand cards found: {len(cards)}')
    for card in cards:
        brand_name = re.search(r'data-brand="([^"]+)"', card)
        bname = brand_name.group(1) if brand_name else 'unknown'
        img_m = re.search(r'<img[^>]+src="([^"]+)"[^>]*>', card)
        img_src = img_m.group(1) if img_m else 'none'
        onerror_m = re.search(r'onerror="([^"]+)"', card)
        onerror = onerror_m.group(1) if onerror_m else 'none'
        print(f'  Brand: {bname:<20} | src: {img_src} | fallback: {onerror}')
