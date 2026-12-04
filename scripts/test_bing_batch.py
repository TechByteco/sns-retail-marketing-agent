import json
import re
import urllib.request
import urllib.parse
import html as html_lib

with open('products_catalog.json', 'r', encoding='utf-8') as f:
    prods = json.load(f)

def clean_search_name(title):
    t = str(title or '').strip()
    # Strip store markers like R , (R), (C), Rs prefix/suffix noise while keeping brand, item & size
    t = re.sub(r'\s*\([RCrc]\)\s*', ' ', t)
    # Leading standalone R or after weight like "100G R Santoor Soap" or "R Colgate"
    t = re.sub(r'^R\s+', '', t, flags=re.IGNORECASE)
    t = re.sub(r'^(\d+(?:\.\d+)?\s*(?:G|KG|ML|LTR|L|RS|N|PCS|GM|GMS)\s+)R\s+', r'\1', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+R\s+', ' ', t, flags=re.IGNORECASE)
    # Common retail abbreviations
    t = re.sub(r'\bPara\b', 'Parachute', t, flags=re.IGNORECASE)
    t = re.sub(r'\bHim\b', 'Himalaya', t, flags=re.IGNORECASE)
    t = re.sub(r'\bGk\b', '', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

unupdated = [p for p in prods if (p.get('image_url') or '').startswith('http')]
print(f"Total unupdated HTTP products: {len(unupdated)}")
cleaned = [clean_search_name(p['title']) for p in unupdated]
print(f"Unique raw titles: {len(set(p['title'] for p in unupdated))}")
print(f"Unique cleaned titles: {len(set(cleaned))}")

print("\nTesting 10 sample products against Bing Images Async (cc=in):")
samples = [
    unupdated[0], unupdated[100], unupdated[500], unupdated[1000], unupdated[2000],
    unupdated[3000], unupdated[4000], unupdated[5000], unupdated[6000], unupdated[7000]
]

for p in samples:
    q = clean_search_name(p['title'])
    url = f"https://www.bing.com/images/async?q={urllib.parse.quote(q)}&first=0&count=5&adlt=moderate&cc=in&setlang=en-in"
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        with urllib.request.urlopen(req, timeout=8) as r:
            h = r.read().decode('utf-8', errors='ignore')
        iusc = re.findall(r'class="iusc"[^>]*m="([^"]+)"', h)
        if iusc:
            meta = json.loads(html_lib.unescape(iusc[0]))
            murl = meta.get('murl')
            turl = meta.get('turl')
            # Check if murl is accessible
            mstatus = 'SKIP'
            try:
                r2 = urllib.request.Request(murl, method='HEAD', headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(r2, timeout=4) as res2:
                    mstatus = res2.status
            except Exception as e2:
                mstatus = str(e2)[:30]
            print(f"  [{p['id']}] '{p['title']}' -> query='{q}'\n     murl ({mstatus}): {murl}\n     turl: {turl}")
        else:
            print(f"  [{p['id']}] '{p['title']}' -> query='{q}' -> NO RESULTS")
    except Exception as e:
        print(f"  [{p['id']}] '{p['title']}' -> ERROR: {e}")
