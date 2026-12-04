import urllib.request
import urllib.parse
import json
import re

q = "Aashirvaad Atta 1Kg"

print("=== Inspect Bing Image HTML structure ===")
url = f"https://www.bing.com/images/search?q={urllib.parse.quote(q)}&form=HDRSC2&first=1"
req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'en-IN,en;q=0.9'
})
with urllib.request.urlopen(req, timeout=10) as r:
    html = r.read().decode('utf-8', errors='ignore')
    print("Bing HTML len:", len(html))
    # Find <a class="iusc" m="...">
    iusc = re.findall(r'class="iusc"[^>]*m="([^"]+)"', html)
    print("iusc count:", len(iusc))
    import html as html_lib
    for item in iusc[:3]:
        meta = json.loads(html_lib.unescape(item))
        print(" ", meta.get('t'), "->", meta.get('murl'), "| turl:", meta.get('turl'))

print("\n=== Test Yahoo Image Search ===")
yurl = f"https://images.search.yahoo.com/search/images?p={urllib.parse.quote(q)}"
try:
    req = urllib.request.Request(yurl, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    })
    with urllib.request.urlopen(req, timeout=10) as r:
        yhtml = r.read().decode('utf-8', errors='ignore')
        print("Yahoo len:", len(yhtml))
        imgs = re.findall(r'data-src=[\'"](https?://[^\'"]+)[\'"]', yhtml)
        if not imgs:
            imgs = re.findall(r'<img[^>]+src=[\'"](https?://tse[^\'"]+|https?://s\.yimg\.com/[^\'"]+)[\'"]', yhtml)
        print("Yahoo imgs:", len(imgs), imgs[:3])
except Exception as e:
    print("Yahoo err:", e)

print("\n=== Test India OpenFoodFacts API (search-a-licious) ===")
off_url = f"https://in.openfoodfacts.org/api/v2/search?categories_tags_en=&brands_tags=&fields=code,product_name,image_front_small_url,image_front_url&page_size=5"
# Also search.openfoodfacts.org:
off_search = f"https://search.openfoodfacts.org/search?q={urllib.parse.quote('Aashirvaad Atta')}&page_size=5"
try:
    req = urllib.request.Request(off_search, headers={'User-Agent': 'SNSRetailAgent/1.0'})
    with urllib.request.urlopen(req, timeout=10) as r:
        d = json.loads(r.read().decode('utf-8'))
        hits = d.get('hits', [])
        print("search.openfoodfacts hits:", len(hits))
        for h in hits[:3]:
            print(" ", h.get('product_name'), "->", h.get('image_front_url') or h.get('image_url'))
except Exception as e:
    print("search.openfoodfacts err:", e)
