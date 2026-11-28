import os
import glob

prods = sorted(os.listdir('images/products'))
print(f"Total product images in images/products: {len(prods)}")
for p in prods[:40]:
    print(f"  {p}")
