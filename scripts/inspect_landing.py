import os
import re

for fn in ['index.html', 'landing.html', 'presentation.html', 'photo.html', 'photos.html']:
    if not os.path.exists(fn):
        continue
    with open(fn, 'r', encoding='utf-8') as f:
        text = f.read()
    imgs = re.findall(r'<img[^>]+>', text)
    print(f"{fn}: {len(imgs)} img tags")
    for i in imgs[:10]:
        print(f"  {i[:100]}")
