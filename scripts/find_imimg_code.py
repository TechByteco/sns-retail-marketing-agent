import os

results = []
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['.git', 'node_modules', '.gemini']):
        continue
    for file in files:
        if file.endswith(('.html', '.js')):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                if 'imimg.com' in content:
                    results.append((path, content.count('imimg.com')))

for p, c in sorted(results):
    print(f"{p}: {c}")
