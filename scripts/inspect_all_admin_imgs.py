import re

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

imgs = re.findall(r'<img[^>]+>', text)
print(f"Total img tags in admin.html: {len(imgs)}")
for idx, i in enumerate(imgs):
    has_onerror = 'onerror' in i
    print(f"[{idx+1}] onerror={has_onerror}: {i[:100]}")
