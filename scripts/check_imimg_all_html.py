import glob

for hf in glob.glob('*.html'):
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        t = f.read()
    c = t.count('imimg.com')
    if c > 0:
        print(f"{hf}: {c} occurrences of imimg.com")
