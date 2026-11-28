with open('store.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('=== STORE.HTML VERIFICATION ===')
print('Hero banner:', '/images/hero/hero-basket.jpg' in text)
print('Deal 1 (Dairy):', '/images/deals/dairy.jpg' in text)
print('Deal 2 (Rice):', '/images/deals/rice.jpg' in text)
print('Deal 3 (Pulses):', '/images/deals/pulses.jpg' in text)
print('Brand SVG helper defined:', 'function getBrandSvgFallback' in text)
print('Brand error handler defined:', 'function handleBrandImgError' in text)
print('Safe initStore implemented:', 'renderBrandMarquee deferred' in text)
print('imimg.com in deal cards or hero:', any(k in text for k in ['hero-banner-img" src="https://5.imimg', 'alt="Rice" class="w-20 h-20 rounded-xl object-cover border border-white/80 shadow-md flex-shrink-0" src="https://5.imimg']))
