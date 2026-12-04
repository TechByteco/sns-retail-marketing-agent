import urllib.request
import urllib.parse
import json
import re

queries = [
    "Aashirvaad Atta 1Kg",
    "Hamam Soap 100G",
    "Tata Salt 1Kg",
]

print("=== 1. Testing OpenFoodFacts Search API ===")
for q in queries[:2]:
    url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={urllib.parse.quote(q)}&search_simple=1&action=process&json=1&page_size=3"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'SNSRetailAgent/1.0'})
        with urllib.request.urlopen(req, timeout=8) as r:
            d = json.loads(r.read().decode('utf-8'))
            prods = d.get('products', [])
            img = prods[0].get('image_front_url') or prods[0].get('image_url') if prods else None
            print(f"  {q} -> count={len(prods)}, first={img}")
    except Exception as e:
        print(f"  {q} -> err: {e}")

print("\n=== 2. Testing Bing Images HTML Search ===")
for q in queries[:2]:
    url = f"https://www.bing.com/images/search?q={urllib.parse.quote(q + ' product')}&first=1"
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9'
        })
        with urllib.request.urlopen(req, timeout=8) as r:
            html = r.read().decode('utf-8', errors='ignore')
            # Extract murl
            murls = re.findall(r'murl&quot;:&quot;(https?://[^&]+?)&quot;', html)
            if not murls:
                murls = re.findall(r'"murl":"(https?://[^"]+)"', html)
            print(f"  {q} -> status={r.status}, matches={len(murls)}, first={murls[0] if murls else None}")
    except Exception as e:
        print(f"  {q} -> err: {e}")
