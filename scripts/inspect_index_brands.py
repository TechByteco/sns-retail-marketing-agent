with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, l in enumerate(lines):
    if '/images/brands/' in l:
        print(f"Line {idx+1}: {l.strip()[:100]}")
