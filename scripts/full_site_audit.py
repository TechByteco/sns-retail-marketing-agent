import os
import re
import glob

html_files = [f for f in glob.glob('*.html') if not f.startswith('pre_model')]
print(f"Auditing {len(html_files)} root HTML files: {html_files}")

# 1. Check all image sources and broken references across HTML files
imimg_refs = {}
openfood_refs = {}
missing_local_assets = []
all_fetches = set()
all_nav_links = set()

for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Image tags
    img_tags = re.findall(r'<img[^>]+>', content, re.IGNORECASE)
    for tag in img_tags:
        src_m = re.search(r'src=["\']([^"\']+)["\']', tag)
        if src_m:
            src = src_m.group(1)
            if 'imimg.com' in src:
                imimg_refs.setdefault(hf, []).append(src)
            elif 'openfoodfacts.org' in src:
                openfood_refs.setdefault(hf, []).append(src)
            elif not src.startswith(('http://', 'https://', 'data:', '${', 'javascript:')):
                # local asset check
                clean_src = src.split('?')[0].split('#')[0]
                if clean_src.startswith('/'):
                    rel_path = clean_src[1:]
                else:
                    rel_path = clean_src
                
                # Check root and public
                if not os.path.exists(rel_path) and not os.path.exists(os.path.join('public', rel_path)):
                    missing_local_assets.append((hf, src))

    # Script src tags
    script_tags = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', content, re.IGNORECASE)
    for src in script_tags:
        if not src.startswith(('http://', 'https://', '//')):
            clean_src = src.split('?')[0].split('#')[0]
            rel_path = clean_src[1:] if clean_src.startswith('/') else clean_src
            if not os.path.exists(rel_path) and not os.path.exists(os.path.join('public', rel_path)):
                missing_local_assets.append((hf, f"Script: {src}"))

    # Link href tags
    link_tags = re.findall(r'<link[^>]+href=["\']([^"\']+)["\']', content, re.IGNORECASE)
    for href in link_tags:
        if not href.startswith(('http://', 'https://', '//', 'data:')):
            clean_href = href.split('?')[0].split('#')[0]
            rel_path = clean_href[1:] if clean_href.startswith('/') else clean_href
            if not os.path.exists(rel_path) and not os.path.exists(os.path.join('public', rel_path)):
                missing_local_assets.append((hf, f"Link: {href}"))

    # Fetch calls
    fetches = re.findall(r'fetch\(["\'`](/api/[^"\'`\?\s]+)["\'`]', content)
    for endp in fetches:
        all_fetches.add((hf, endp))

    # Navigation hrefs
    navs = re.findall(r'href=["\']([^"\'#][^"\']*)["\']', content)
    for n in navs:
        if not n.startswith(('http://', 'https://', 'tel:', 'mailto:', 'javascript:', 'data:')):
            all_nav_links.add((hf, n))

print("\n--- IMIMG.COM REFERENCES ---")
for hf, srcs in imimg_refs.items():
    print(f"  {hf} ({len(srcs)}):")
    for s in set(srcs):
        print(f"    - {s[:90]}")

print("\n--- OPENFOODFACTS REFERENCES ---")
for hf, srcs in openfood_refs.items():
    print(f"  {hf} ({len(srcs)}):")
    for s in set(srcs):
        print(f"    - {s[:90]}")

print("\n--- MISSING LOCAL ASSETS ---")
for hf, asset in missing_local_assets:
    print(f"  {hf}: {asset}")

print("\n--- ALL FRONTEND API CALLS ---")
# Check if API endpoints exist in api/index.js and server.js
with open('api/index.js', 'r', encoding='utf-8') as f:
    api_backend = f.read()
with open('server.js', 'r', encoding='utf-8') as f:
    server_backend = f.read()

missing_api_endpoints = []
for hf, endp in sorted(all_fetches):
    # check regex or substring
    clean_e = endp.split('${')[0]
    # Check if route pattern in api_backend or server_backend
    base_route = clean_e.rstrip('/')
    if base_route not in api_backend and base_route not in server_backend:
        # Check without /api
        sub_route = base_route.replace('/api/', '/')
        if sub_route not in api_backend and sub_route not in server_backend:
            missing_api_endpoints.append((hf, endp))

print(f"Total unique API fetch targets: {len(all_fetches)}")
print(f"Potential missing or unmatched API endpoints ({len(missing_api_endpoints)}):")
for hf, endp in missing_api_endpoints:
    print(f"  {hf} calls {endp}")

print("\n--- INTERNAL NAVIGATION LINKS ---")
missing_pages = []
for hf, link in sorted(all_nav_links):
    clean_l = link.split('?')[0].split('#')[0]
    if clean_l.endswith('.html'):
        if not os.path.exists(clean_l) and not os.path.exists(os.path.join('public', clean_l)):
            missing_pages.append((hf, link))
    elif clean_l.startswith('/'):
        # Check if corresponding .html exists
        target_html = clean_l.lstrip('/') + '.html'
        if target_html != '.html' and not os.path.exists(target_html) and not os.path.exists(os.path.join('public', target_html)):
            missing_pages.append((hf, link))

print(f"Missing navigation targets ({len(missing_pages)}):")
for hf, target in missing_pages:
    print(f"  {hf} links to {target}")
