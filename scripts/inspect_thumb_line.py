with open('product-images.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, l in enumerate(lines):
    if 'thumb-${p.id}' in l:
        print(f"Line {idx+1}: {l.strip()[:120]}")
        for j in range(max(0, idx-2), min(len(lines), idx+5)):
            print(f"  {j+1}: {lines[j].strip()[:100]}")
