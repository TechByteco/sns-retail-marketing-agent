import os
import urllib.request
import shutil

# Target directories
os.makedirs('images/deals', exist_ok=True)
os.makedirs('public/images/deals', exist_ok=True)
os.makedirs('images/hero', exist_ok=True)
os.makedirs('public/images/hero', exist_ok=True)

downloads = {
    'images/hero/hero-basket.jpg': 'https://images.unsplash.com/photo-1542838132-92c53300491e?auto=format&fit=crop&w=600&q=80',
    'images/deals/dairy.jpg': 'https://images.unsplash.com/photo-1550583724-b2692b85b150?auto=format&fit=crop&w=300&q=80',
    'images/deals/rice.jpg': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&w=300&q=80',
    'images/deals/pulses.jpg': 'https://images.unsplash.com/photo-1596040033229-a9821ebd058d?auto=format&fit=crop&w=300&q=80',
}

for local_path, url in downloads.items():
    print(f'Downloading {url} to {local_path}...')
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = resp.read()
        with open(local_path, 'wb') as f:
            f.write(data)
        print(f'Saved {len(data)} bytes to {local_path}')
    
    # Mirror to public/
    public_path = os.path.join('public', local_path)
    shutil.copyfile(local_path, public_path)
    print(f'Mirrored to {public_path}')

# Create clean brand aliases in images/brands/ and public/images/brands/
brand_map = {
    'aashirvaad.jpg': 'e16b4eb3-b6d3-4858-bfe6-dd6b5599e4a7-Aashirvaad.jpg',
    'aachi.webp': '7c344540-6bc2-4226-91a6-18a3d9c799da-blob.webp',
    'amul.webp': '6bcfd86b-3830-4bfc-8619-986ee84581fc-blob.webp',
    'surfexcel.jpg': '5b6fb9e9-f62f-4909-a58f-567d9fe586f5-Surfexcel.jpg',
    'colgate.webp': 'f52e9dee-0865-4847-8beb-853d7b6f8aac-Colgate.webp',
    'bru.webp': '494d3b17-b09f-448b-b491-b0ee6e64407a-Bru.webp',
    'fortune.webp': '37cb9c9b-7724-4cbc-adbc-51ee91ba017e-blob-4.webp',
    'maggi.jpg': 'b89abe51-5964-44ee-a576-40d16275ceaa-Maggie.jpg',
    'parle.webp': '2286f3cb-335a-4fed-81d8-cf5d946f637b-blob.webp',
    'parachute.jpg': 'c93b11b1-5b5c-47a4-a2cc-69f388a272e3-Parachute.jpg',
    'vim.jpg': '86e6d9c5-48c4-46b9-aab7-f7c6a9bd91c2-Vim.jpg',
    'goodknight.webp': '621a9559-45cb-4539-ac6a-6bc7a749e4c1-Goodknight.webp',
    'brookebond.webp': 'ff6a598d-abe6-43a8-84ac-8b486833046c-brookbond-1.webp',
    'grb.jpg': 'fedf2c52-297a-4012-a310-2297a790f1df-GRB.jpg',
}

for clean_name, orig_name in brand_map.items():
    orig_path = os.path.join('images', 'brands', orig_name)
    if os.path.exists(orig_path):
        target_root = os.path.join('images', 'brands', clean_name)
        target_pub = os.path.join('public', 'images', 'brands', clean_name)
        shutil.copyfile(orig_path, target_root)
        shutil.copyfile(orig_path, target_pub)
        print(f'Created clean alias: {clean_name}')

print('All assets prepared successfully!')
