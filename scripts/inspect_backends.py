with open('api/index.js', 'r', encoding='utf-8') as f:
    text = f.read()

print("api/index.js lines:", len(text.split('\n')))
print("imimg in api/index.js:", 'imimg.com' in text)
print("openfoodfacts in api/index.js:", 'openfoodfacts.org' in text)

with open('server.js', 'r', encoding='utf-8') as f:
    text2 = f.read()

print("server.js lines:", len(text2.split('\n')))
print("imimg in server.js:", 'imimg.com' in text2)
print("openfoodfacts in server.js:", 'openfoodfacts.org' in text2)
