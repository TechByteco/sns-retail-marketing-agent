with open('online-orders.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
fetches = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text)
print("online-orders.html fetches:", fetches)

with open('orders.html', 'r', encoding='utf-8') as f:
    text2 = f.read()

fetches2 = re.findall(r'fetch\(["\'`]([^"\'`]+)["\'`]', text2)
print("orders.html fetches:", fetches2)
