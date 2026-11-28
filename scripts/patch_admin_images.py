with open('admin.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Meta og/twitter & heroImg
old_imimg_rice = 'https://5.imimg.com/data5/SELLER/Default/2021/6/YQ/ZB/VC/52481281/ponni-boiled-rice-500x500.jpg'
content = content.replace(old_imimg_rice, '/images/hero/hero-basket.jpg')
print("1. Replaced og/twitter/heroImg imimg.com rice URL.")

# 2. In getRelevantProductImage, replace remaining imimg.com URLs
imimg_replacements = [
    ("https://5.imimg.com/data5/SELLER/Default/2023/8/337181517/XG/TU/XW/5251707/colgate-strong-teeth-toothpaste-800g-500x500.jpg", "/images/brands/colgate.webp"),
    ("https://5.imimg.com/data5/SELLER/Default/2023/1/VR/WP/QG/192043398/teadust1-500x500.jpg", "/images/brands/bru.webp"),
    ("https://5.imimg.com/data5/SELLER/Default/2023/9/344161864/TQ/EU/TY/38768188/product-jpeg-500x500.png", "/images/deals/pulses.jpg"),
    ("https://5.imimg.com/data5/SELLER/Default/2023/11/363842183/LM/TL/WW/175405/bopp-toor-dal-bag-500x500.jpg", "/images/deals/pulses.jpg"),
    ("https://5.imimg.com/data5/SELLER/Default/2022/9/TU/VG/WT/63187278/clinic-plus-shampoo-500x500.png", "/images/deals/pulses.jpg"),
    ("https://5.imimg.com/data5/SELLER/Default/2024/5/417140327/QR/DA/QI/128348662/61pcvibnvgl-250x250.jpg", "/images/brands/surfexcel.jpg"),
    ("https://5.imimg.com/data5/SELLER/Default/2023/9/347492193/YV/RF/OC/58276089/714vzdjkr6l-sl1500-500x500.jpg", "/images/brands/goodknight.webp"),
]

for old_url, new_url in imimg_replacements:
    cnt = content.count(old_url)
    if cnt > 0:
        content = content.replace(old_url, new_url)
        print(f"2. Replaced {cnt} of {old_url[:50]} with {new_url}")

# 3. Add onerror handlers in renderInventoryList and POS grid
old_inv_img = '<img src="${finalImg}" class="w-12 h-12 rounded-xl object-cover border border-gray-100 shadow-sm flex-shrink-0">'
new_inv_img = '<img src="${finalImg}" onerror="this.onerror=null; this.src=\'/images/deals/pulses.jpg\';" class="w-12 h-12 rounded-xl object-cover border border-gray-100 shadow-sm flex-shrink-0">'
assert old_inv_img in content, "old_inv_img not found"
content = content.replace(old_inv_img, new_inv_img)
print("3. Added onerror to inventory list image.")

old_pos_img = '<img src="${img}" class="w-10 h-10 rounded-lg object-cover border border-gray-100 flex-shrink-0">'
new_pos_img = '<img src="${img}" onerror="this.onerror=null; this.src=\'/images/deals/pulses.jpg\';" class="w-10 h-10 rounded-lg object-cover border border-gray-100 flex-shrink-0">'
assert old_pos_img in content, "old_pos_img not found"
content = content.replace(old_pos_img, new_pos_img)
print("4. Added onerror to POS search grid image.")

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Remaining imimg.com occurrences in admin.html: {content.count('imimg.com')}")
assert content.count('imimg.com') == 0, "admin.html still contains imimg.com"
print("SUCCESS: admin.html fully updated!")
