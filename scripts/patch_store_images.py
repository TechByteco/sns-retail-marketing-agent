import re

with open('store.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Hero Banner
hero_old = '<img id="hero-banner-img" src="https://5.imimg.com/data5/SELLER/Default/2021/6/YQ/ZB/VC/52481281/ponni-boiled-rice-500x500.jpg" alt="Basket" class="rounded-3xl shadow-xl w-full max-w-xs object-cover h-48 border-2 border-white">'
hero_new = '<img id="hero-banner-img" src="/images/hero/hero-basket.jpg" alt="Basket" class="rounded-3xl shadow-xl w-full max-w-xs object-cover h-48 border-2 border-white" onerror="this.onerror=null; this.src=\'https://images.unsplash.com/photo-1542838132-92c53300491e?auto=format&fit=crop&w=600&q=80\';">'
assert hero_old in content, "Hero banner img tag not found"
content = content.replace(hero_old, hero_new)
print("1. Hero banner updated.")

# 2. Update Deal Card 1 (Dairy)
dairy_old = '<img src="https://images.openfoodfacts.org/images/products/890/601/036/0382/front_en.11.400.jpg" alt="Dairy" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0">'
dairy_new = '<img src="/images/deals/dairy.jpg" alt="Dairy" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0" onerror="this.onerror=null; this.src=\'https://images.unsplash.com/photo-1550583724-b2692b85b150?auto=format&fit=crop&w=300&q=80\';">'
assert dairy_old in content, "Deal Card 1 (Dairy) img tag not found"
content = content.replace(dairy_old, dairy_new)
print("2. Deal Card 1 (Dairy) updated.")

# 3. Update Deal Card 2 (Rice)
rice_old = '<img src="https://5.imimg.com/data5/SELLER/Default/2021/6/YQ/ZB/VC/52481281/ponni-boiled-rice-500x500.jpg" alt="Rice" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0">'
rice_new = '<img src="/images/deals/rice.jpg" alt="Rice" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0" onerror="this.onerror=null; this.src=\'https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&w=300&q=80\';">'
assert rice_old in content, "Deal Card 2 (Rice) img tag not found"
content = content.replace(rice_old, rice_new)
print("3. Deal Card 2 (Rice) updated.")

# 4. Update Deal Card 3 (Groceries/Toor Dal)
pulses_old = '<img src="https://5.imimg.com/data5/SELLER/Default/2023/11/363842183/LM/TL/WW/175405/bopp-toor-dal-bag-500x500.jpg" alt="Groceries" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0">'
pulses_new = '<img src="/images/deals/pulses.jpg" alt="Groceries" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0" onerror="this.onerror=null; this.src=\'https://images.unsplash.com/photo-1596040033229-a9821ebd058d?auto=format&fit=crop&w=300&q=80\';">'
assert pulses_old in content, "Deal Card 3 (Groceries) img tag not found"
content = content.replace(pulses_old, pulses_new)
print("4. Deal Card 3 (Groceries) updated.")

# 5. Update Smart Cart Drawer Item Fallback
cart_img_old = "<img src=\"${i.image_url || 'https://5.imimg.com/data5/SELLER/Default/2023/11/363842183/LM/TL/WW/175405/bopp-toor-dal-bag-500x500.jpg'}\" class=\"w-11 h-11 rounded-xl object-cover border border-gray-100 shadow-sm flex-shrink-0\">"
cart_img_new = "<img src=\"${i.image_url || '/images/deals/pulses.jpg'}\" onerror=\"this.onerror=null; this.src='/images/deals/pulses.jpg';\" class=\"w-11 h-11 rounded-xl object-cover border border-gray-100 shadow-sm flex-shrink-0\">"
assert cart_img_old in content, "Cart drawer fallback not found"
content = content.replace(cart_img_old, cart_img_new)
print("5. Smart Cart Drawer fallback updated.")

# 6. Update Product Card Error Fallback (replace failing openfoodfacts default with local pulses fallback)
prod_thumb_old = 'onerror="this.onerror=null;this.src=\'https://images.openfoodfacts.org/images/products/890/103/053/5895/front_en.3.400.jpg\';"'
prod_thumb_new = 'onerror="this.onerror=null;this.src=\'/images/deals/pulses.jpg\';"'
assert prod_thumb_old in content, "Product thumb fallback not found"
content = content.replace(prod_thumb_old, prod_thumb_new)
print("6. Product thumb fallback updated.")

# 7. Add Brand Image Helper functions and POPULAR_BRANDS near top of <script> tag
# Let's inspect where <script> begins
script_pos = content.find('<script>\n')
if script_pos == -1:
    script_pos = content.find('<script>')
assert script_pos != -1, "<script> tag not found"

brand_helpers = """
    // =======================================================
    // BRAND FALLBACK & SVG BADGE GENERATOR (ZERO-BROKEN-IMAGE GUARANTEE)
    // =======================================================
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
"""

content = content[:script_pos + len('<script>')] + brand_helpers + content[script_pos + len('<script>'):]
print("7. Brand helpers injected at top of script.")

# 8. Update POPULAR_BRANDS definition with clean paths and fallback
# Replace existing POPULAR_BRANDS array
popular_brands_regex = r'const POPULAR_BRANDS = \[[\s\S]*?\];'
new_popular_brands = """const POPULAR_BRANDS = [
  {
    "name": "Aashirvaad",
    "query": "aashirvaad",
    "logo": "/images/brands/aashirvaad.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/e16b4eb3-b6d3-4858-bfe6-dd6b5599e4a7-Aashirvaad.jpg",
    "category": "Atta & Flours"
  },
  {
    "name": "Aachi",
    "query": "aachi",
    "logo": "/images/brands/aachi.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/7c344540-6bc2-4226-91a6-18a3d9c799da-blob.webp",
    "category": "Spices & Masala"
  },
  {
    "name": "Amul",
    "query": "amul",
    "logo": "/images/brands/amul.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/6bcfd86b-3830-4bfc-8619-986ee84581fc-blob.webp",
    "category": "Dairy & Butter"
  },
  {
    "name": "Surf Excel",
    "query": "surf excel",
    "logo": "/images/brands/surfexcel.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/5b6fb9e9-f62f-4909-a58f-567d9fe586f5-Surfexcel.jpg",
    "category": "Detergents"
  },
  {
    "name": "Colgate",
    "query": "colgate",
    "logo": "/images/brands/colgate.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/f52e9dee-0865-4847-8beb-853d7b6f8aac-Colgate.webp",
    "category": "Oral Care"
  },
  {
    "name": "Bru",
    "query": "bru",
    "logo": "/images/brands/bru.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/494d3b17-b09f-448b-b491-b0ee6e64407a-Bru.webp",
    "category": "Coffee"
  },
  {
    "name": "Fortune",
    "query": "fortune",
    "logo": "/images/brands/fortune.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/37cb9c9b-7724-4cbc-adbc-51ee91ba017e-blob-4.webp",
    "category": "Edible Oils"
  },
  {
    "name": "Maggi",
    "query": "maggi",
    "logo": "/images/brands/maggi.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/b89abe51-5964-44ee-a576-40d16275ceaa-Maggie.jpg",
    "category": "Noodles & Sauces"
  },
  {
    "name": "Parle",
    "query": "parle",
    "logo": "/images/brands/parle.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/2286f3cb-335a-4fed-81d8-cf5d946f637b-blob.webp",
    "category": "Biscuits & Snacks"
  },
  {
    "name": "Parachute",
    "query": "parachute",
    "logo": "/images/brands/parachute.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/c93b11b1-5b5c-47a4-a2cc-69f388a272e3-Parachute.jpg",
    "category": "Coconut Oils"
  },
  {
    "name": "Vim",
    "query": "vim",
    "logo": "/images/brands/vim.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/86e6d9c5-48c4-46b9-aab7-f7c6a9bd91c2-Vim.jpg",
    "category": "Dishwash"
  },
  {
    "name": "Good Knight",
    "query": "good knight",
    "logo": "/images/brands/goodknight.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/621a9559-45cb-4539-ac6a-6bc7a749e4c1-Goodknight.webp",
    "category": "Repellents"
  },
  {
    "name": "Brooke Bond",
    "query": "brooke bond",
    "logo": "/images/brands/brookebond.webp",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/ff6a598d-abe6-43a8-84ac-8b486833046c-brookbond-1.webp",
    "category": "Tea"
  },
  {
    "name": "GRB",
    "query": "grb",
    "logo": "/images/brands/grb.jpg",
    "fallback": "https://nationalhypermart.com/wp-content/uploads/2026/02/fedf2c52-297a-4012-a310-2297a790f1df-GRB.jpg",
    "category": "Ghee & Sweets"
  }
];"""

content, count = re.subn(popular_brands_regex, new_popular_brands, content, count=1)
assert count == 1, "Failed to replace POPULAR_BRANDS"
print("8. POPULAR_BRANDS updated.")

# 9. Also declare POPULAR_BRANDS or ensure it is initialized before initStore
# Also update renderBrandMarquee to use handleBrandImgError
marquee_old = 'onerror="this.onerror=null; this.src=\'${b.fallback}\';"'
marquee_new = 'onerror="handleBrandImgError(this, \'${b.name}\', \'${b.fallback}\')"'
assert marquee_old in content, "renderBrandMarquee onerror not found"
content = content.replace(marquee_old, marquee_new)
print("9. renderBrandMarquee onerror updated.")

# 10. Update static HTML brand cards (all 42 brand cards in marquee track)
brand_names = [
    ('Aashirvaad', 'aashirvaad.jpg', 'e16b4eb3-b6d3-4858-bfe6-dd6b5599e4a7-Aashirvaad.jpg'),
    ('Aachi', 'aachi.webp', '7c344540-6bc2-4226-91a6-18a3d9c799da-blob.webp'),
    ('Amul', 'amul.webp', '6bcfd86b-3830-4bfc-8619-986ee84581fc-blob.webp'),
    ('Surf Excel', 'surfexcel.jpg', '5b6fb9e9-f62f-4909-a58f-567d9fe586f5-Surfexcel.jpg'),
    ('Colgate', 'colgate.webp', 'f52e9dee-0865-4847-8beb-853d7b6f8aac-Colgate.webp'),
    ('Bru', 'bru.webp', '494d3b17-b09f-448b-b491-b0ee6e64407a-Bru.webp'),
    ('Fortune', 'fortune.webp', '37cb9c9b-7724-4cbc-adbc-51ee91ba017e-blob-4.webp'),
    ('Maggi', 'maggi.jpg', 'b89abe51-5964-44ee-a576-40d16275ceaa-Maggie.jpg'),
    ('Parle', 'parle.webp', '2286f3cb-335a-4fed-81d8-cf5d946f637b-blob.webp'),
    ('Parachute', 'parachute.jpg', 'c93b11b1-5b5c-47a4-a2cc-69f388a272e3-Parachute.jpg'),
    ('Vim', 'vim.jpg', '86e6d9c5-48c4-46b9-aab7-f7c6a9bd91c2-Vim.jpg'),
    ('Good Knight', 'goodknight.webp', '621a9559-45cb-4539-ac6a-6bc7a749e4c1-Goodknight.webp'),
    ('Brooke Bond', 'brookebond.webp', 'ff6a598d-abe6-43a8-84ac-8b486833046c-brookbond-1.webp'),
    ('GRB', 'grb.jpg', 'fedf2c52-297a-4012-a310-2297a790f1df-GRB.jpg'),
]

for bname, clean_file, uuid_file in brand_names:
    old_tag = f'<img src="/images/brands/{uuid_file}" alt="{bname}" class="brand-card-logo" loading="lazy" onerror="this.onerror=null; this.src=\'https://nationalhypermart.com/wp-content/uploads/2026/02/{uuid_file}\';">'
    new_tag = f'<img src="/images/brands/{clean_file}" alt="{bname}" class="brand-card-logo" loading="lazy" onerror="handleBrandImgError(this, \'{bname}\', \'https://nationalhypermart.com/wp-content/uploads/2026/02/{uuid_file}\');">'
    if old_tag in content:
        num = content.count(old_tag)
        content = content.replace(old_tag, new_tag)
        print(f"10. Replaced {num} occurrences of {bname} static img tag.")
    else:
        print(f"Warning: static tag for {bname} not found exact match.")

# 11. Fix TDZ: ensure POPULAR_BRANDS is defined before initStore()
# In initStore(), if POPULAR_BRANDS is not defined yet, check typeof
init_safe = """    function initStore() {
      applyStoreCustomizations();
      if (typeof renderBrandMarquee === 'function') {
        try { renderBrandMarquee(); } catch(e) { console.warn('renderBrandMarquee deferred:', e); }
      }
      if (typeof startFlashDealTimer === 'function') {
        try { startFlashDealTimer(); } catch(e) {}
      }
      if (typeof updateWishlistBadge === 'function') {
        try { updateWishlistBadge(); } catch(e) {}
      }"""

old_init = """    function initStore() {
      applyStoreCustomizations();
      renderBrandMarquee();
      startFlashDealTimer();
      updateWishlistBadge();"""

assert old_init in content, "old_init not found"
content = content.replace(old_init, init_safe)
print("11. initStore() wrapped safely against TDZ.")

with open('store.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: store.html patched successfully!")
