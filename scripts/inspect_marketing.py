with open('marketing.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
fetches = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text)
print("marketing.html fetches:", fetches)

imgs = re.findall(r'<img[^>]+>', text)
print(f"marketing.html total img tags: {len(imgs)}")
for i in imgs:
    print(" ", i[:100])
