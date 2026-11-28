for fn in ['master.html', 'master-login.html', 'bill_history.html', 'diagnostics.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        text = f.read()
    import re
    fetches = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text)
    imgs = re.findall(r'<img[^>]+>', text)
    print(f"{fn}: {len(fetches)} fetches, {len(imgs)} imgs")
    for ep in fetches:
        print(f"  fetch: {ep}")
    for im in imgs:
        print(f"  img: {im[:80]}")
