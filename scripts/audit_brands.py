import re

with open('store.html', 'r', encoding='utf-8') as f:
    text = f.read()

matches = re.findall(r"filterByBrand\(['\"]([^'\"]+)['\"]\)", text)
print('Unique filterByBrand calls:', set(matches))

brand_imgs = re.findall(r'<img[^>]+class=[\'"]brand-card-logo[\'"][^>]*>', text)
print(f'Total brand-card-logo img tags: {len(brand_imgs)}')
for img in brand_imgs[:5]:
    print(' ', img)
