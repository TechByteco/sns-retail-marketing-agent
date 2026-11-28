with open('admin.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, l in enumerate(lines):
    if 'imimg.com' in l or 'openfoodfacts.org' in l:
        print(f"Line {idx+1}: {l.strip()[:120]}")
