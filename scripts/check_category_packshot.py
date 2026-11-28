with open('store.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'function getCategoryPackshot[^{]+{[^}]+}', text)
print(f"store.html getCategoryPackshot occurrences: {len(matches)}")
if 'getCategoryPackshot' in text:
    print("Found getCategoryPackshot in store.html")
    for idx, l in enumerate(text.split('\n')):
        if 'getCategoryPackshot' in l:
            print(f"Line {idx+1}: {l.strip()[:100]}")
else:
    print("Not in store.html")
