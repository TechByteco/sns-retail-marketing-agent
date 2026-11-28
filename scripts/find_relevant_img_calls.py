with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.split('\n')
for idx, l in enumerate(lines):
    if 'getRelevantProductImage' in l:
        print(f"Line {idx+1}: {l.strip()[:100]}")
