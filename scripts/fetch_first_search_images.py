import json
import os
import re
import time
import threading
import urllib.request
import urllib.parse
import html as html_lib
from concurrent.futures import ThreadPoolExecutor, as_completed

LIST_FILE = 'scripts/unupdated_products_list.json'
CACHE_FILE = 'scripts/auto_search_image_cache.json'

with open(LIST_FILE, 'r', encoding='utf-8') as f:
    unupdated = json.load(f)

cache = {}
if os.path.exists(CACHE_FILE):
    try:
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            cache = json.load(f)
    except Exception:
        cache = {}

# Unique queries in order
unique_queries = []
seen_q = set()
for item in unupdated:
    q = item['search_query']
    if q and q not in seen_q:
        seen_q.add(q)
        unique_queries.append(q)

pending = [q for q in unique_queries if q not in cache]
print(f"Total unupdated items: {len(unupdated)} | Unique queries: {len(unique_queries)} | Cached: {len(cache)} | Pending: {len(pending)}", flush=True)

RELIABLE_MURL_DOMAINS = (
    'm.media-amazon.com',
    'images-na.ssl-images-amazon.com',
    'images.openfoodfacts.org',
    'images.openbeautyfacts.org',
    'upload.wikimedia.org',
    'cdn.shopify.com',
    'rukminim1.flixcart.com',
    'rukminim2.flixcart.com',
)

BLOCKED_MURL_DOMAINS = (
    'imimg.com',
    'apollo247',
    'vecteezy.com',
    'shutterstock.com',
    'dreamstime.com',
    'istockphoto.com',
    '123rf.com',
    'alamy.com',
)

def simplify_fallback_query(q):
    # Remove bracketed pack codes, slashes, asterisks, +Free, price tokens like 10Rs
    s = re.sub(r'\([^)]*\)', ' ', q)
    s = re.sub(r'\b\d+\s*[*x/+-]\s*\d+\b', ' ', s, flags=re.IGNORECASE)
    s = re.sub(r'\b\d+(?:\.\d+)?\s*(?:Rs|Free)\b', ' ', s, flags=re.IGNORECASE)
    s = re.sub(r'[^a-zA-Z0-9\s.&-]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def pick_best_image(iusc_list):
    for raw in iusc_list:
        try:
            meta = json.loads(html_lib.unescape(raw))
        except Exception:
            continue
        murl = (meta.get('murl') or '').strip()
        turl = (meta.get('turl') or '').strip()
        if not turl and not murl:
            continue
        # Validate murl safety
        murl_ok = (
            murl.startswith('https://')
            and ' ' not in murl
            and '[' not in murl
            and ']' not in murl
            and not any(bad in murl.lower() for bad in BLOCKED_MURL_DOMAINS)
        )
        # Prefer reliable fast CDNs for murl, otherwise use Bing edge CDN turl (guaranteed 200 & no hotlink block)
        if murl_ok and any(dom in murl.lower() for dom in RELIABLE_MURL_DOMAINS):
            return {'image_url': murl, 'image_fallback': turl or murl, 'murl': murl, 'turl': turl, 'title': meta.get('t', '')}
        elif turl.startswith('https://'):
            return {'image_url': turl, 'image_fallback': turl, 'murl': murl, 'turl': turl, 'title': meta.get('t', '')}
        elif murl_ok:
            return {'image_url': murl, 'image_fallback': murl, 'murl': murl, 'turl': turl, 'title': meta.get('t', '')}
    return None

def bing_search_once(q):
    url = f"https://www.bing.com/images/async?q={urllib.parse.quote(q)}&first=0&count=5&adlt=moderate&cc=in&setlang=en-in"
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-IN,en;q=0.9'
    })
    with urllib.request.urlopen(req, timeout=12) as r:
        if r.status == 429:
            raise RuntimeError('HTTP_429_RATE_LIMIT')
        h = r.read().decode('utf-8', errors='ignore')
    if 'captcha' in h.lower() and 'iusc' not in h:
        raise RuntimeError('CAPTCHA_DETECTED')
    iusc = re.findall(r'class="iusc"[^>]*m="([^"]+)"', h)
    return pick_best_image(iusc)

def fetch_for_query(q):
    last_err = None
    for attempt in range(3):
        try:
            res = bing_search_once(q)
            if not res:
                fq = simplify_fallback_query(q)
                if fq and fq != q:
                    res = bing_search_once(fq)
            if not res:
                # Try adding 'india product'
                fq = simplify_fallback_query(q) or q
                words = fq.split()
                if len(words) > 2:
                    res = bing_search_once(' '.join(words[:3]))
            return q, res, None
        except Exception as e:
            last_err = str(e)
            if 'HTTP_429' in last_err or 'CAPTCHA' in last_err or '429' in last_err:
                return q, None, last_err
            time.sleep(0.6 * (attempt + 1))
    return q, None, last_err

lock = threading.Lock()
abort_flag = threading.Event()
start_time = time.time()
done_count = 0
hit_count = 0
miss_count = 0

def save_cache():
    tmp = CACHE_FILE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cache, f, ensure_ascii=False)
    os.replace(tmp, CACHE_FILE)

if pending:
    with ThreadPoolExecutor(max_workers=14) as ex:
        futures = {ex.submit(fetch_for_query, q): q for q in pending}
        for fut in as_completed(futures):
            q, res, err = fut.result()
            with lock:
                done_count += 1
                if err and ('429' in err or 'CAPTCHA' in err):
                    print(f"\n[ABORT] Rate limit / challenge detected: {err}", flush=True)
                    abort_flag.set()
                    save_cache()
                    break
                if res:
                    cache[q] = res
                    hit_count += 1
                else:
                    cache[q] = {'image_url': None, 'error': err or 'no_result'}
                    miss_count += 1

                if done_count % 150 == 0 or done_count == len(pending):
                    save_cache()
                    elapsed = time.time() - start_time
                    rate = done_count / max(elapsed, 0.1)
                    eta = (len(pending) - done_count) / max(rate, 0.1)
                    print(f"[{done_count}/{len(pending)}] hits={hit_count} miss={miss_count} rate={rate:.1f}/s ETA={eta:.0f}s", flush=True)

save_cache()
print(f"FINISHED! Total cached={len(cache)} hits_this_run={hit_count} miss_this_run={miss_count}", flush=True)
