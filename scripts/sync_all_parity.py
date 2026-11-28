import os
import shutil
import filecmp

files_to_sync = [
    'admin.html',
    'store.html',
    'login.html',
    'index.html',
    'landing.html',
    'online-orders.html',
    'orders.html',
    'ai-analytics.html',
    'product-images.html',
    'initial_products.json',
    'products_catalog.json',
    'rani_products.json',
]

for fn in files_to_sync:
    pub_path = os.path.join('public', fn)
    if os.path.exists(fn):
        with open(fn, 'rb') as f_src:
            data = f_src.read()
        with open(pub_path, 'wb') as f_dst:
            f_dst.write(data)
        is_match = filecmp.cmp(fn, pub_path, shallow=False)
        print(f"Synced {fn} -> {pub_path} (identical: {is_match}, {len(data)} bytes)")

print("\nDual copy synchronization complete!")
