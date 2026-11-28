import re

brand_helpers = """
  <script>
    function getBrandSvgFallback(brandName) {
      const colors = {
        'Aashirvaad': ['#f59e0b', '#d97706'],
        'Aachi': ['#ef4444', '#dc2626'],
        'Amul': ['#3b82f6', '#1d4ed8'],
        'Surf Excel': ['#06b6d4', '#0284c7'],
        'Colgate': ['#f43f5e', '#e11d48'],
        'Bru': ['#a16207', '#78350f'],
        'Fortune': ['#eab308', '#ca8a04'],
        'Maggi': ['#facc15', '#eab308'],
        'Parle': ['#f97316', '#c2410c'],
        'Parachute': ['#14b8a6', '#0f766e'],
        'Vim': ['#22c55e', '#15803d'],
        'Good Knight': ['#6366f1', '#4338ca'],
        'Brooke Bond': ['#b91c1c', '#7f1d1d'],
        'GRB': ['#f59e0b', '#b45309']
      };
      const pair = colors[brandName] || ['#10b981', '#047857'];
      const c1 = pair[0], c2 = pair[1];
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="120" height="80" viewBox="0 0 120 80"><defs><linearGradient id="g_${brandName.replace(/\\s+/g, '')}" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="${c1}"/><stop offset="100%" stop-color="${c2}"/></linearGradient></defs><rect width="120" height="80" rx="16" fill="url(#g_${brandName.replace(/\\s+/g, '')})"/><text x="60" y="46" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif" font-size="13" font-weight="900" fill="#ffffff" text-anchor="middle">${brandName}</text></svg>`;
      return 'data:image/svg+xml;utf8,' + encodeURIComponent(svg);
    }

    function handleBrandImgError(img, brandName, fallbackUrl) {
      if (!img) return;
      img.onerror = null;
      if (fallbackUrl && img.src !== fallbackUrl) {
        img.src = fallbackUrl;
        img.onerror = function() {
          img.onerror = null;
          img.src = getBrandSvgFallback(brandName);
        };
      } else {
        img.src = getBrandSvgFallback(brandName);
      }
    }
  </script>
"""

brand_map = [
    ('Aashirvaad', 'e16b4eb3-b6d3-4858-bfe6-dd6b5599e4a7-Aashirvaad.jpg', 'aashirvaad.jpg'),
    ('Aachi', '7c344540-6bc2-4226-91a6-18a3d9c799da-blob.webp', 'aachi.webp'),
    ('Amul', '6bcfd86b-3830-4bfc-8619-986ee84581fc-blob.webp', 'amul.webp'),
    ('Surf Excel', '5b6fb9e9-f62f-4909-a58f-567d9fe586f5-Surfexcel.jpg', 'surfexcel.jpg'),
    ('Colgate', 'f52e9dee-0865-4847-8beb-853d7b6f8aac-Colgate.webp', 'colgate.webp'),
    ('Bru', '494d3b17-b09f-448b-b491-b0ee6e64407a-Bru.webp', 'bru.webp'),
    ('Fortune', '37cb9c9b-7724-4cbc-adbc-51ee91ba017e-blob-4.webp', 'fortune.webp'),
    ('Maggi', 'b89abe51-5964-44ee-a576-40d16275ceaa-Maggie.jpg', 'maggi.jpg'),
    ('Parle', '2286f3cb-335a-4fed-81d8-cf5d946f637b-blob.webp', 'parle.webp'),
    ('Parachute', 'c93b11b1-5b5c-47a4-a2cc-69f388a272e3-Parachute.jpg', 'parachute.jpg'),
    ('Vim', '86e6d9c5-48c4-46b9-aab7-f7c6a9bd91c2-Vim.jpg', 'vim.jpg'),
    ('Good Knight', '621a9559-45cb-4539-ac6a-6bc7a749e4c1-Goodknight.webp', 'goodknight.webp'),
    ('Brooke Bond', 'ff6a598d-abe6-43a8-84ac-8b486833046c-brookbond-1.webp', 'brookebond.webp'),
    ('GRB', 'fedf2c52-297a-4012-a310-2297a790f1df-GRB.jpg', 'grb.jpg'),
]

for filename in ['index.html', 'landing.html']:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Inject brand_helpers before </head>
    if 'function handleBrandImgError' not in content:
        content = content.replace('</head>', brand_helpers + '\n</head>')

    for bname, uuid_file, clean_file in brand_map:
        # Regex search for img tag
        old_pattern = rf'<img\s+src="/images/brands/{uuid_file}"\s+alt="{re.escape(bname)}"[^>]*>'
        new_tag = f'<img src="/images/brands/{clean_file}" alt="{bname}" loading="lazy" class="h-10 w-auto object-contain transition group-hover:scale-105" onerror="handleBrandImgError(this, \'{bname}\', \'https://nationalhypermart.com/wp-content/uploads/2026/02/{uuid_file}\');">'
        content, count = re.subn(old_pattern, new_tag, content)
        print(f"{filename}: Replaced {count} of {bname}")

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print("SUCCESS: index.html and landing.html updated!")
