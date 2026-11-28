with open('ai-analytics.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
fetches = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text)
print("ai-analytics.html fetches:", fetches)

imgs = re.findall(r'<img[^>]+>', text)
print(f"ai-analytics.html total img tags: {len(imgs)}")
for i in imgs:
    print(" ", i[:100])
