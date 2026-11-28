with open('product-images.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
fetches = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text)
print("product-images.html fetches:", fetches)

imgs = re.findall(r'<img[^>]+>', text)
print(f"product-images.html total img tags: {len(imgs)}")
for i in imgs:
    print(" ", i[:100])
