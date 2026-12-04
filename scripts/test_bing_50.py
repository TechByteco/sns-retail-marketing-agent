import json
import re
import time
import urllib.request
import urllib.parse
import html as html_lib
from concurrent.futures import ThreadPoolExecutor, as_completed

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

def clean_search_name(title):
    t = str(title or '').strip()
    t = re.sub(r'\s*\([RCrc]\)\s*', ' ', t)
    t = re.sub(r'^R\s+', '', t, flags=re.IGNORECASE)
    t = re.sub(r'^(\d+(?:\.\d+)?\s*(?:G|KG|ML|LTR|L|RS|N|PCS|GM|GMS)\s+)R\s+', r'\1', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+R\s+', ' ', t, flags=re.IGNORECASE)
    t = re.sub(r'\bPara\b', 'Parachute', t, flags=re.IGNORECASE)
    t = re.sub(r'\bHim\b', 'Himalaya', t, flags=re.IGNORECASE)
    t = re.sub(r'\bGk\b', '', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

unupdated = [p for p in prods if (p.get('image_url') or '').startswith('http')]
# Pick 50 evenly spaced products
step = max(1, len(unupdated) // 50)
sample_50 = [unupdated[i * step] for i in range(50)]

def fetch_first_image(p):
    q = clean_search_name(p['title'])
    url = f"https://www.bing.com/images/async?q={urllib.parse.quote(q)}&first=0&count=5&adlt=moderate&cc=in&setlang=en-in"
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-IN,en;q=0.9'
    })
    with urllib.request.urlopen(req, timeout=10) as r:
        h = r.read().decode('utf-8', errors='ignore')
    iusc = re.findall(r'class="iusc"[^>]*m="([^"]+)"', h)
    if not iusc:
        return p['id'], q, None, None, len(h)
    meta = json.loads(html_lib.unescape(iusc[0]))
    return p['id'], q, meta.get('murl'), meta.get('turl'), len(h)

t0 = time.time()
ok = 0
fail = 0
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = [ex.submit(fetch_first_image, p) for p in sample_50]
    for fut in as_completed(futs):
        try:
            pid, q, murl, turl, hlen = fut.result()
            if turl or murl:
                ok += 1
            else:
                fail += 1
                print(f"MISS [{pid}] {q} (html_len={hlen})")
        except Exception as e:
            fail += 1
            print(f"ERR: {e}")

dt = time.time() - t0
print(f"50 queries completed in {dt:.2f}s -> ok={ok}, fail={fail} ({ok/dt:.1f} q/s)")
