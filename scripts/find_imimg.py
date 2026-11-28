import os

imimg_files = []
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['.git', 'node_modules', '.gemini']):
        continue
    for file in files:
        if file.endswith(('.html', '.js', '.json')):
            path = os.path.join(root, file)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    cnt = content.count('imimg.com')
                    if cnt > 0:
                        imimg_files.append((path, cnt))
            except Exception:
                pass

print(f'Total files with imimg.com: {len(imimg_files)}')
for p, c in imimg_files:
    print(f'  {p}: {c}')
