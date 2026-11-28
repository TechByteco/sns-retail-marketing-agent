import shutil
import os

# Mirror store.html to public/store.html in binary mode
with open('store.html', 'rb') as f:
    data = f.read()
with open('public/store.html', 'wb') as f:
    f.write(data)

print(f'Synced store.html to public/store.html ({len(data)} bytes)')
