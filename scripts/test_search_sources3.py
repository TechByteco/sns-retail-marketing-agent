import urllib.request
import urllib.parse
import json
import re
import html as html_lib

for q in ["Aashirvaad Atta 1Kg", "Hamam Soap 100g", "Tata Salt 1Kg", "Colgate Strong Teeth 100g"]:
    print(f"\n=== Query: {q} ===")
    # 1. search.openfoodfacts.org
    try:
        u1 = f"https://search.openfoodfacts.org/search?q={urllib.parse.quote(q)}&page_size=3"
        req = urllib.request.Request(u1, headers={'User-Agent': 'SNSRetailAgent/1.0'})
        with urllib.request.urlopen(req, timeout=8) as r:
            d = json.loads(r.read().decode('utf-8'))
            hits = d.get('hits', [])
            print("  OFF Search:", len(hits), "|", (hits[0].get('product_name'), hits[0].get('image_front_url') or hits[0].get('image_url')) if hits else None)
    except Exception as e:
        print("  OFF Search err:", e)

    # 2. Bing async/images API
    try:
        u2 = f"https://www.bing.com/images/async?q={urllib.parse.quote(q)}&first=0&count=5&adlt=moderate&qft=&cc=in&setlang=en-in"
        req = urllib.request.Request(u2, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        })
        with urllib.request.urlopen(req, timeout=8) as r:
            html = r.read().decode('utf-8', errors='ignore')
            iusc = re.findall(r'class="iusc"[^>]*m="([^"]+)"', html)
            if iusc:
                meta = json.loads(html_lib.unescape(iusc[0]))
                print("  Bing Async:", len(iusc), "|", meta.get('t'), "->", meta.get('murl'), "| turl:", meta.get('turl'))
            else:
                print("  Bing Async: 0 matches, len=", len(html))
    except Exception as e:
        print("  Bing Async err:", e)

    # 3. Google Images (tbm=isch)
    try:
        u3 = f"https://www.google.com/search?tbm=isch&q={urllib.parse.quote(q + ' jpg')}"
        req = urllib.request.Request(u3, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        })
        with urllib.request.urlopen(req, timeout=8) as r:
            ghtml = r.read().decode('utf-8', errors='ignore')
            tbns = re.findall(r'https://encrypted-tbn0\.gstatic\.com/images\?q=tbn:[^"\'\\\s]+', ghtml)
            print("  Google isch:", r.status, "len=", len(ghtml), "tbns=", len(tbns), tbns[0] if tbns else None)
    except Exception as e:
        print("  Google isch err:", e)
