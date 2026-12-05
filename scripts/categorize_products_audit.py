import json
import re
from collections import Counter

_WB_RE_CACHE = {}

def parse_store_title(title):
    t = str(title or '').strip()
    m = re.match(r'^(\d+(?:\.\d+)?\s*(?:G|GM|GMS|KG|KGS|ML|LTR|L|RS|N|NO|NOS|PC|PCS|PKT|PKTS|PGS|PAGES|BOX|TAB|CAPS|M|INCH)?(?:\s*[*x+/]\s*\d+(?:\.\d+)?\s*(?:G|ML|RS|N|PCS|PGS|PAGES)?)?)\s+[RCrc]\s+(.+)$', t, re.IGNORECASE)
    if m:
        return m.group(1).strip(), re.sub(r'\s*\([RCrc]\)\s*$', '', m.group(2).strip()).strip()
    m2 = re.match(r'^R\s+(.+)$', t, re.IGNORECASE)
    if m2:
        return '', re.sub(r'\s*\([RCrc]\)\s*$', '', m2.group(1).strip()).strip()
    m3 = re.match(r'^(\d+(?:\.\d+)?\s*(?:G|GM|GMS|KG|KGS|ML|LTR|L|RS|N|PCS|PGS|PAGES))\s+(.+)$', t, re.IGNORECASE)
    if m3:
        return m3.group(1).strip(), re.sub(r'\s*\([RCrc]\)\s*$', '', m3.group(2).strip()).strip()
    return '', re.sub(r'\s*\([RCrc]\)\s*$', '', t).strip()

def wb_match(patterns, text):
    for p in patterns:
        if p.startswith('~'):
            if p[1:] in text:
                return True
        else:
            rx = _WB_RE_CACHE.get(p)
            if rx is None:
                rx = re.compile(r'(?:^|[^a-z0-9])' + re.escape(p) + r'(?:$|[^a-z0-9])')
                _WB_RE_CACHE[p] = rx
            if rx.search(text):
                return True
    return False

def classify_product(raw_title):
    qty, name = parse_store_title(raw_title)
    n = re.sub(r'\s+', ' ', name.lower()).strip()

    def has_any(patterns):
        return wb_match(patterns, n)

    # 1. Disposable Cups/Plates & Home Utility
    if has_any([
        'tea cup', 'tea cups', 'paper cup', 'paper cups', 'ice cup', 'chicken cup', 'chiken cup',
        'paper plate', 'paper plates', 'battery', 'batteries', 'nippo', 'eveready', 'duracell',
        'philips', 'bulb', 'blub', 'led', 'lighter', 'gas lighter', 'brio', 'rope', 'towel',
        'egg box', 'silver foil', 'aluminium foil', 'foil', 'tissue', 'napkin', 'tooth pick',
        'toothpic', 'toothpick', 'toothpicks', 'comb', 'combs', 'hanger', 'padlock', 'lock',
        'torch', 'milton', 'water bottle', 'watter bottel', 'thermos', 'flask', 'container',
        'mug', 'bucket', 'buket', 'basket', 'strainer', 'sponge', 'knife', 'undial', 'money bank',
        'cloth clip', 'cloth clips', 'm-seal', 'mseal', 'ear bud', 'jelly buds', 'buds',
        'umbrella', 'mat', 'cooker', 'peper roll', 'paper roll', 'bio bag', 'carry bag',
        'garbage bag', 'garbage bags', 'clean bag', 'clean large bag', 'battol'
    ]) and not has_any(['bisleri', 'kinley', 'bailley', 'aquafina', 'mineral water', 'parachute', 'parachut', 'para', 'jasmine', 'oil', 'shampoo', 'sauce', 'ketchup', 'honey', 'milk', 'lotus', 'surf', 'harima', 'vim', 'water 500', 'water 1', 'water 2', '500ml', '1ltr', '2ltr', 'rose water', 'doms', 'apsara', 'flair', 'pencil', 'pen', 'note', 'paper mat', 'exam paper']):
        return 'Home Utility, Kitchen & Electrical'
    if has_any(['bottle']) and not has_any(['para', 'parachute', 'parachut', 'jasmine', 'oil', 'shampoo', 'sauce', 'ketchup', 'honey', 'milk', 'water', 'bisleri', 'kinley', 'bailley', 'harima', 'vim', 'surf', 'soap', 'wash', 'hair', 'feeding', 'baby']):
        return 'Home Utility, Kitchen & Electrical'

    # 2. Baby Care
    if has_any([
        'pampers', 'mamy poko', 'mamypoko', 'poko pants', 'huggies', 'diaper', 'diapers',
        'cerelac', 'lactogen', 'nan pro', 'baby', 'johnson', 'johnsons', 'tender flo', 'nipple',
        'feeder', 'teether', 'tedi', 'teddy'
    ]) and not has_any(['baby potato', 'baby corn', 'murukku', 'mixture', 'snack', 'snacks']):
        return 'Baby Care'

    # 3. Check Scrub Pads / Monkey 555 / Cleaning BEFORE Feminine Hygiene 'pads'
    if has_any([
        'monkey 555', 'scrub pad', 'scrub pads', 'scotch brite', 'scrubber', 'sabena',
        'cleaning powder', 'bleaching powder', 'bleaching', 'bleching'
    ]):
        return 'Cleaning, Laundry & Pest Control'

    # 4. Feminine Hygiene & Adult Care
    if has_any([
        'whisper', 'stayfree', 'sofy', 'comfy', 'sanitary', 'pantyliner', 'vwash', 'v-wash',
        'menstrual', "pad's", 'pads', 'xl pad', 'veet', 'evereve', 'everve', 'period panties',
        'panties', 'snug fit', 'friends diaper', 'adult diaper'
    ]):
        return 'Feminine Hygiene & Care'

    # 5. Stationery & Office Supplies
    if has_any([
        'doms', 'domes', 'apsara', 'natraj', 'nataraj', 'flair', 'hauser', 'reynolds', 'rorito',
        'linc', 'classmate', 'camlin', 'faber castell', 'figo', 'hillman', 'thilak pvc',
        'pencil', 'pencils', 'eraser', 'sharpener', 'notebook', 'note book', 'long note',
        'king note', 'smart note', 'saathi note', 'youva', 'diary', 'note cover', 'exam paper',
        'a4seet', 'a4 sheet', 'spb', 'sketch', 'crayon', 'crayons', 'water colour', 'tempera',
        'highlighter', 'high lighter', 'marker', 'whitener', 'fevicol', 'fevikwik', 'fevi stick',
        'glue', 'scissor', 'scissors', 'stapler', 'clipboard', 'chart paper', 'brown sheet',
        'scale', 'compass box', 'geometry', 'exam pad', 'sticky note', 'ball pen', 'gel pen',
        'ink pen', 'pen', 'pens', 'bril ink', 'chalk piece', 'file', 'folder', 'cello tape',
        'tape', 'rubber band', 'pages', 'paper mat', 'ballons', 'ballon', 'balloon', 'binder',
        'slate', 'cello', 'leads', 'note'
    ]) and not has_any(['dairy', 'amulya', 'milk', 'butter', 'chocolate', 'fabric', 'rin', 'paper cup', 'paper plate', 'oil', 'penne']):
        return 'Stationery & Office Supplies'

    # 6. Pooja Needs & Agarbatti
    if has_any([
        'agarbatti', 'agarbathi', 'agarpathi', 'sambrani', 'benzoin', 'dhoop', 'soodam',
        'camphor', 'karpooram', 'kumkum', 'viboothi', 'vibhuti', 'thiruneeru', 'sandhanam',
        'chandan', 'dheepam', 'deepam', 'pooja', 'lamp oil', 'vilakku', 'vilaku', 'agal',
        'akal', 'thiri', 'wick', 'wicks', 'incense', 'mangaldeep', 'cycle pure', 'cycle',
        'zed black', 'swamy krishna', 'swamis', 'gopuram', 'dasangam', 'javadhu', 'javad',
        'match box', 'aim match', 'roja mark', 'supari', 'pakku', 'betel', 'sandalum',
        'bathi', 'batti', 'cones', 'cone', 'camel', 'candle', 'candles', 'candel', 'candels',
        'lia', 'bharat vasi', 'attar', 'nakshatra', 'dharsni', 'dharsini'
    ]) and not has_any(['ice', 'ice cream', 'chhoco', 'choco', 'cornetto', 'yellow', 'essence', 'colour', 'color']):
        return 'Pooja Needs & Agarbatti'

    # 7. Health, OTC & Wellness
    if has_any([
        'iodex', 'vicks', 'xtrastrong', 'zandu', 'amrutanjan', 'amurutanjan', 'moov', 'volini',
        'balm', 'eno', 'pudin', 'hajmola', 'digene', 'electral', 'glucose', 'glucon', 'ors',
        'band aid', 'bandaid', 'hansaplast', 'cotton', 'antiseptic', 'savlon', 'nivaran',
        'strepsils', 'inhaler', 'koflet', 'honitus', 'chyawanprash', 'ointment', 'pain',
        'isabgol', 'boroline', 'medicine', 'tablet', 'capsule', 'syrup', 'saridon', 'headache',
        'dettol antiseptic', 'dettol liquid', 'dettol original'
    ]) and not has_any(['mango', 'rose', 'sharbat', 'first glass', 'nannari', 'chocolate', 'hershey', 'hair', 'mosquito', 'soap', 'hand wash', 'handwash', 'skincare', 'cool']):
        return 'Health, OTC & Wellness'

    # 8. Bath Soaps & Handwash
    if has_any([
        'soap', 'soaps', 'santoor', 'hamam', 'lifebuoy', 'lifeboy', 'lifebouy', 'lux',
        'medimix', 'cinthol', 'mysore sandal', 'pears', 'rexona', 'liril', 'chandrika',
        'margo', 'power soap', 'nature pow', 'nature power', 'gokul', 'maya supreme', 'fiama',
        'vivel', 'motis', 'dettol', 'hand wash', 'handwash', 'body wash', 'bodywash',
        'shower gel', 'sanitizer', 'sanitiser', 'shikakai soap', 'sandal soap', 'bath bar',
        't-glo'
    ]) and not has_any(['detergent', 'washing', 'dish', 'floor', 'talc', 'antiseptic', 'shave', 'shaving', 'liquid']):
        return 'Bath Soaps & Handwash'
    if has_any(['dove']) and not has_any(['hair', 'shampoo', 'conditioner', 'chocolate']):
        return 'Bath Soaps & Handwash'

    # 9. Oral Care & Toothpastes
    if has_any([
        'colgate', 'collgate', 'sensodyne', 'sensodent', 'close up', 'closeup', 'pepsodent',
        'dabur red', 'meswak', 'babool', 'vicco', 'dant kanti', 'listerine', 'oral-b', 'oral b',
        'cibaca', 'zig zag', 'zigzag', 'toothbrush', 'tooth brush', 'toothpaste', 'tooth paste',
        'toothpowder', 'tooth powder', 'thooth powder', 'thooth', 'mouthwash', 'tongue cleaner',
        'active salt', 'maxfresh', 'max fresh', 'vedshakti', 'freshgel', 'fresh gel', 'freh gel',
        'strong teeth', 'gopal', 'complete care paste', 'anchor', 'namboodiri'
    ]) or (has_any(['paste']) and not has_any(['aachi', 'sakthi', 'puliyotharai', 'rice paste', 'ginger', 'garlic', 'tamarind', 'curry', 'chilli', 'masala', 'tomato'])):
        return 'Oral Care & Toothpastes'
    if has_any(['brush']) and not has_any(['shoe', 'toilet', 'cloth', 'scrub', 'bottle', 'paint', 'doms', 'floor', 'sink']):
        return 'Oral Care & Toothpastes'

    # 10. Hair Care & Shampoos
    if has_any([
        'shampoo', 'shammpoo', 'conditioner', 'tresemme', 'clinic plus', 'sunsilk', 'sun silk',
        'head & shoulder', 'head&shoulder', 'head & shoulders', 'head and shoulders', 'shoulders',
        'pantene', 'meera', 'chik', 'karthicka', 'karthika', 'nyle', 'indulekha', 'kesh king',
        'navratna', 'vatika', 'nihar', 'bajaj almond', 'amla', 'parachute', 'parachut', 'para',
        'pottle', 'vvd', 'hair oil', 'hair colour', 'hair color', 'hair dye', 'hair fall',
        'hairwash', 'hair wash', 'garnier', 'godrej expert', 'streax', 'vasmol', 'black rose',
        'livon', 'set wet', 'thailam', 'beer sham', 'dandruff', 'velvette', 'flaxseed gel',
        'anti hair fall', 'mediker'
    ]) or (has_any(['dove']) and has_any(['hair', 'shampoo', 'conditioner', 'intense repair', 'daily shine'])):
        return 'Hair Care & Shampoos'

    # 11. Cleaning, Laundry & Pest Control
    if has_any([
        'surf', 'ariel', 'rin', 'tide', 'wheel', 'henko', 'sunlight', 'arasan', 'ujala',
        'comfort', 'vanish', 'ezee', 'ala', 'revive', 'stiffener', 'detergent', 'washing',
        'matic', 'top load', 'top lod', 'front load', 'stain', 'fabric', 'vim', 'pril', 'exo',
        'dazzl', 'dishwash', 'dish wash', 'scrubber', 'scrub', 'scotch brite', 'harpic', 'lizol',
        'domex', 'colin', 'nimyle', 'phenyle', 'phenyl', 'germichek', 'bleach', 'bleching',
        'bleaching', 'acid', 'cleaner', 'cleaning', 'clean', 'floor', 'toilet', 'glass clean',
        'good knight', 'goodknight', 'good night', 'all out', 'allout', 'mortein', 'hit', 'maxo',
        'mosquito', 'coil', 'cockroach', 'aero', 'aer', 'air pplug', 'air fresh', 'freshner',
        'odonil', 'odomos', 'freshener', 'broom', 'mop', 'mops', 't-glo', 'swachh', 'monkey 555',
        'mugi', 'enzo', 'good home', 'napthalin', 'naphthalene', 'ant powder', 'pitambari',
        'kiwi', 'shoe polish', 'polish', 'waso', 'bubbblie', 'power clean', 'gio power',
        'godrej are', 'godrej air', 'active wash', 'clean silver', 'shoe brush', 'cloth brush',
        'toilet brush', 'homr guard', 'sabena', 'liquid'
    ]) and not has_any(['paraffin', 'sweet', 'glucose', 'juice', 'milk', 'oil']):
        return 'Cleaning, Laundry & Pest Control'

    # 12. Skin Care, Cosmetics & Fragrances
    if has_any([
        'glow&lovely', 'glow & lovely', 'glowlovely', 'fair & lovely', 'fair&lovely', 'fairever',
        'ponds', "pond's", 'nivea', 'vaseline', 'yardley', 'yardly', 'park aven', 'park avenue',
        'fogg', 'axe', 'wild stone', 'denver', 'spinz', 'enchanteur', 'cuticura', 'layer', 'eva',
        'jass', 'deo', 'deodorant', 'perfume', 'scent', 'body spray', 'spray', 'talc', 'talcum',
        'white tone', 'shower to shower', 'nycil', 'face wash', 'facewash', 'fashwash',
        'face musk', 'face mask', 'face powder', 'face cream', 'moisturizer', 'moisturizing',
        'lotion', 'sunscreen', 'serum', 'lacto calamine', 'boroplus', 'vi-john', 'gillette',
        'gillete', 'silvermax', 'shaving', 'shave', 'blade', 'razor', 'aftershave', 'kajal',
        'kajail', 'eyeliner', 'eyeshadow', 'bindi', 'nail polish', 'lip balm', 'lipstick',
        'magic lip', 'natural glow', 'rose water', 'saffron cream', 'cream', 'charcoal',
        'everyuth', 'clean & clear', 'banjaras', "banjara's", 'cold cream', 'dazller', 'dazzler',
        'kiss beauty', 'al nuaim', 'asta berry', 'floral madly', 'flowerz', 'vcare',
        'skin whitening', 'maison des aromes', 'maiso des aromes', 'himalaya', 'blue heaven',
        'heaven'
    ]) and not has_any(['ice cream', 'biscuit', 'cookies', 'oreo', 'bourbon', 'treat', 'milk bikis', 'wafer', 'cake', 'malkist', 'chocilate', 'chocolate', 'pringles', 'lays', 'sour cream']):
        return 'Skin Care, Cosmetics & Fragrances'

    # 13. Dairy, Milk & Butter
    if has_any([
        'milk shake', 'milkshake', 'chocolate shake', 'butterscotch', 'amil kool', 'amul kool',
        'badam drink', 'rose milk', 'milk', 'curd', 'thayir', 'buttermilk', 'moru', 'lassi',
        'paneer', 'panner', 'cheese', 'butter', 'amul', 'arokya', 'aavin', 'hatsun',
        'milky mist', 'milkymist', 'milka', 'cavins', 'cavin', 'smoodh', 'amulya', 'dairy',
        'yogurt', 'khoya', 'sundae', 'sorbet'
    ]) and not has_any(['dairy milk', 'gadbury', 'cadbury', 'milk bikis', 'milkybar', 'biscuit', 'cookies', 'good day', 'rusk', 'parotta', 'ice cream', 'icecream', 'chocolate bar', 'bar']):
        return 'Dairy, Milk & Butter'

    # 14. Ice Cream & Frozen Foods
    if has_any([
        'ice cream', 'icecream', 'vesta', 'arun', 'kwality', 'kulfi', 'cassata', 'cornetto',
        'magnum', 'parotta', 'paroota', 'chapathi', 'chapati', 'vannila ice', 'vanilla ice',
        'choco bar', 'chocobar', 'sundae', 'sorbet', 'koyas', 'cone'
    ]) and not has_any(['chocolate pack', 'muffin', 'biscuit', 'oreo', 'agarbatti', 'agarbathi', 'sambrani']):
        return 'Ice Cream & Frozen Foods'

    # 15. Cooking Oils & Ghee
    if has_any([
        'oil', 'ennai', 'kadalennai', 'nallennai', 'thengai', 'sunflower', 'sun flower',
        'gingelly', 'sesame', 'groundnut', 'rice bran', 'mustard oil', 'olive oil', 'palm oil',
        'gold winner', 'idhayam', 'fortune', 'saffola', 'sundrop', 'mr gold', 'mr.gold', 'svs',
        'kamalam', 'dalda', 'vanaspati', 'ghee', 'grb', 'rkg', 'udhaya krishna', 'hat ghee'
    ]) and not has_any(['soan', 'pickle', 'biscuit', 'boiled', 'basmati']):
        return 'Cooking Oils & Ghee'

    # 16. Tea, Coffee & Health Drinks
    if has_any([
        'tea', 'dustea', 'chai', '3 roses', '3-roses', '3roses', 'three roses', 'chakra gold',
        'avt', 'taj mahal', 'red label', 'brooke bond', 'tata tea', 'kannan devan', 'taaza',
        'coffee', 'bru', 'nescafe', 'sunrise', 'narasu', 'cothas', 'levista', 'continental',
        'boost', 'horlicks', 'bournvita', 'bour vita', 'complan', 'milo', 'pediasure',
        'protinex', 'ragi malt', 'health mix', 'sathu maavu', 'kopiko'
    ]) and not has_any(['lolipop', 'lollipop', 'candy']):
        return 'Tea, Coffee & Health Drinks'

    # 17. Beverages, Juices & Water
    if has_any([
        'coca cola', 'coke', 'pepsi', 'sprite', '7up', '7 up', 'fanta', 'mirinda', 'limca',
        'thums up', 'mountain dew', 'mountan dew', 'bovonto', 'campa', 'camba', 'camp cola',
        'soda', 'slice', 'maaza', 'frooti', 'maa', 'tropicana', 'real', 'paper boat', 'paper baat',
        'appy', 'fizz', 'juice', 'sharbat', 'syrup', 'nannari', 'squash', 'rooh afza',
        'tang', 'rasna', 'red bull', 'sting', 'monster', 'bisleri', 'kinley', 'bailley',
        'aquafina', 'water', 'fruitnik', 'drink', 'drinnk', 'falloda', 'falooda', 'cool drink',
        'beverage', 'minute maid', 'limonata', 'nimbu pani', 'rosae mix', 'starwberry mix',
        'strawberry mix', 'bush', 'icy basil', 'shake', 'sun crush', 'crush', 'litchi', 'pineapple'
    ]) and not has_any(['rose water', 'toilet', 'water colour', 'dark fantasy', 'cooking soda', 'baking', 'parotta', 'cake', 'biscuit', 'candy', 'jam']):
        return 'Beverages, Juices & Water'

    # 18. Chocolates, Candies & Sweets
    if has_any([
        'chocolate', 'chocilate', 'choco', 'chco', 'dairy milk', 'cadbury', 'cardbury', 'gadbury',
        'kitkat', 'kit kat', '5 star', '5star', 'perk', 'munch', 'gems', 'milkybar',
        'temptations', 'ferrero', 'snickers', 'fuse', 'nabati', 'gone mad', 'lotte',
        'chocopie', 'choco pie', 'candyman', 'candy', 'cndy', 'alpenliebe', 'alpenlibe',
        'eclair', 'eclairs', 'melody', 'lollipop', 'lolipop', 'bubble gum', 'trubble gum',
        'chewing gum', 'boomer', 'center fresh', 'halls', 'mentos', 'kopiko', 'toffee',
        'soan papdi', 'soan cake', 'mysore pak', 'laddu', 'halwa', 'jamun', 'gulab jamun',
        'payasam mix', 'kheer', 'hoppin', 'pop', 'lavian', 'magnm', 'chikki', 'mittai',
        'burfi', 'peda', 'sweet', 'shots', 'chupa chups', 'tictac', 'tic tac', 'campco',
        'all rounder', 'chhoco', 'kinder joy', 'choki stix', 'jelly', 'coco'
    ]) and not has_any(['chocos', 'milkshake', 'shake', 'biscuit', 'cookies', 'good day', 'brownie', 'cake', 'muffin', 'bourbon', 'dark fantasy', 'jelly buds', 'tea cup', 'halwa mix', 'cocoa powder', 'coconut']):
        return 'Chocolates, Candies & Sweets'

    # 19. Biscuits, Cakes & Bakery
    if has_any([
        'biscuit', 'biscuits', 'biscut', 'biscuts', 'cookie', 'cookies', 'rusk', 'toast',
        'cake', 'muffin', 'muffins', 'brownie', 'pastry', 'pie', 'bread', 'bun', 'plum',
        'croissant', 'donut', 'wafer', 'cracker', 'britannia', 'parle', 'good day', 'marie',
        'bourbon', 'milk bikis', '50-50', '5050', 'nutrichoice', 'nutri choice', 'oreo',
        'dark fantasy', 'jimjam', 'jim jam', 'treat', 'hide & seek', 'monaco', 'krackjack',
        'tiger', 'little hearts', 'malkist', 'unibic', 'wonrich', 'elite', 'creme',
        'sunfeast', 'sunfest', 'karachi', 'moms magic', "mom's magic", 'bounce', 'jaya maha',
        'bauli', 'moonfils', 'chipa chip', 'gobbles', 'nice', 'winkies'
    ]) and not has_any(['soap', 'potato', 'potazos', 'bhujia', 'puttu', 'atta', 'maida', 'puttupodi', 'soan cake']):
        return 'Biscuits, Cakes & Bakery'

    # 20. Snacks, Chips & Namkeen
    if has_any([
        'chips', 'crisp', 'lays', "lay's", 'bingo', 'mad angles', 'kurkure', 'cheetos',
        'too yumm', 'pringles', 'puffcorn', 'potazos', 'rings', 'haldiram', 'a2b', 'bhujia',
        'mixture', 'murukku', 'sev', 'om podi', 'ompodi', 'boondi', 'thattai', 'seedai',
        'pakoda', 'namkeen', 'popcorn', 'act ii', 'aci ii', 'snack', 'snacks', 'puffs',
        'masala peanuts', 'kadalai mittai', 'fryums', 'tedhe medhe', 'teti', 'baby murukku',
        'varukadalai'
    ]):
        return 'Snacks, Chips & Namkeen'

    # 21. Noodles, Pasta & Breakfast
    if has_any([
        'noodle', 'noodles', 'noodel', 'noodels', 'maggi', 'yippee', 'top ramen', 'chings',
        'semia', 'semiya', 'seemiya', 'vermicelli', 'pasta', 'pastha', 'savorit', 'macaroni',
        'soup', 'knorr', 'oats', 'quaker', 'kellogg', "kellogg's", 'chocos', 'cornflakes',
        'corn flakes', 'muesli', 'dosa mix', 'idli mix', 'pongal', 'venpongal', 'upma',
        'instant mix', 'batter', 'parotta', 'paroota', 'chapati', 'chapathi'
    ]):
        return 'Noodles, Pasta & Breakfast'

    # 22. Sauces, Pickles & Spreads
    if has_any([
        'pickle', 'urugai', 'achar', 'thokku', 'ketchup', 'sauce', 'tomato sauce', 'chilli sauce',
        'soya sauce', 'vinegar', 'jam', 'kissan', 'mayonnaise', 'mayo', 'peanut butter',
        'nutella', 'chutney', 'tutti frutti', 'tuty furuty', 'tuty fruti', 'furtyfurty',
        'tutty', 'murabba', 'spread', 'custard powder', 'cocoa powder'
    ]) and not has_any(['muffin', 'cake', 'rajam']):
        return 'Sauces, Pickles & Spreads'

    # 23. Dry Fruits, Nuts & Dates
    if has_any([
        'dates', 'lion', 'kinjo', 'kismiss', 'raisin', 'raisins', 'badam', 'baatham', 'almond',
        'almonds', 'cashew', 'munthiri', 'pista', 'bistha', 'pistachio', 'walnut', 'anjeer',
        'athi palam', 'athipalam', 'fig', 'dry fruit', 'dry fruits', 'dry nuts', 'nuts',
        'nut mix', 'chia', 'flax seed', 'pumpkin seed', 'nilakadalai', 'peanut', 'peanuts',
        'verkkadalai', 'vellari vethai', 'sabja'
    ]) and not has_any(['honey', 'oil', 'biscuit', 'soap', 'cream', 'drink']):
        return 'Dry Fruits, Nuts & Dates'

    # 24. Spices, Masala & Seasonings (check before Flour and before Sugar so masala/salt stays here)
    if has_any([
        'masala', 'masal', 'aachi', 'aache', 'sakthi', 'shakthi', 'preethi', 'everest',
        'catch', 'mdh', 'chilli', 'chilly', 'milagai', 'turmeric', 'manjal', 'pepper',
        'milagu', 'cumin', 'jeera', 'seeragam', 'jeeragam', 'karuserakam', 'coriander',
        'dhania', 'malli', 'mustard', 'kadugu', 'kaduku', 'fenugreek', 'venthayam', 'methi',
        'asafoetida', 'asofoetida', 'asafotida', 'perungayam', 'berukayam', 'hing', 'lg',
        'clove', 'krambu', 'cardamom', 'elakkai', 'elachi', 'cinnamon', 'pattai', 'fennel',
        'sombu', 'anachipoo', 'tamarind', 'puli', 'salt', 'sald', 'uppu', 'kalluppu', 'kal uppu',
        'sambar', 'rasam', 'garam', 'biryani', 'briyani', 'biriyani', 'curry', 'chicken65',
        'chicken 65', '65 masala', 'mutton', 'fish roast', 'fish fry', 'pakoda', 'fry mix',
        'hapima', 'garlic paste', 'ginger paste', 'ginger garlic', 'rice paste', 'puliyotharai',
        'appalam', 'applam', 'appala', 'appallam', 'papad', 'vadam', 'vadakam', 'vathal',
        'spice', 'seasoning', 'oregano', 'rosemary', 'kalpasam', 'sukku', 'baking',
        'cooking soda', 'sodapu', 'essence', 'agend', 'food colour', 'orange red',
        'lemon rice', 'dhall rice', 'bonda', 'bajji', 'kasuri methi', 'ell', 'sesame seed'
    ]):
        return 'Spices, Masala & Seasonings'

    # 25. Atta, Flours & Sooji
    if has_any([
        'atta', 'flour', 'maida', 'maidha', 'rava', 'ravai', 'sooji', 'besan', 'mavu',
        'maavu', 'puttu', 'puttupodi', 'idiyappam', 'wheat', 'samba', 'ragi flour',
        'corn flour', 'cornflour', 'rice flour', 'kozhukattai', 'gram flour', 'aashirvaad',
        'aakka', 'aakaa', 'naga', 'yeast'
    ]) and not has_any(['semia', 'vermicelli', 'biscuit', 'oil', 'noodle', 'chapati']):
        return 'Atta, Flours & Sooji'

    # 26. Rice, Dhall & Pulses (check BEFORE Sugar so Parry's Rice stays in Rice)
    if has_any([
        'rice', 'ponni', 'poni', 'basmati', 'arisi', 'pacharisi', 'pachaarisi', 'puzhungal',
        'seeraga', 'idli rice', 'rajabogam', 'rajabokam', 'raja bhogam', 'silky gold',
        'venkateshwara', 'ayyappan', 'nawab', 'blackrice', 'dhall', 'dhal', 'dal', 'paruppu',
        'parupu', 'parrupu', 'barubu', 'ulunthu', 'uluthu', 'ulundhu', 'uluntham', 'thuvaram',
        'toor', 'moong', 'urad', 'pasiparupu', 'pasipayaru', 'pachai', 'payaru', 'thatambayaru',
        'channa', 'chana', 'sundal', 'kadalai', 'pattani', 'peas', 'rajma', 'beens', 'beans',
        'gram', 'lentil', 'avul', 'aval', 'pori', 'thinai', 'varagu', 'samai', 'kambu', 'ragi',
        'kolu', 'kollu', 'kanam', 'solam', 'cholam', 'mochai', 'karamani', 'millet', 'javvarisi',
        'javarise', 'javarici', 'sago', 'udhayam', 'uthayam', 'neela narayanan', 'nala',
        'amman ulunthu', 'bosstech', 'vip ponni', 'kurunai', 'karuppu', 'manachanallur'
    ]):
        return 'Rice, Dhall & Pulses'

    # 27. Sugar, Jaggery & Honey
    if has_any([
        'sugar', 'sakkarai', 'jaggery', 'vellam', 'karupatti', 'kalkandu', 'panagkarkandu',
        'panankarkandu', 'karkandu', 'honey', 'thean', "parry's", 'parrys', 'sweetener',
        'sugar free'
    ]) and not has_any(['tea', 'biscuit', 'soap', 'rice']):
        return 'Sugar, Jaggery & Honey'

    # 28. Fresh Produce, Eggs & Dried Fish
    if has_any([
        'onion', 'poondu', 'garlic', 'buthina', 'pudina', 'tomato', 'potato', 'ginger',
        'karuvadu', 'karuvaadu', 'dried fish', 'apple', 'banana', 'papali', 'papaya',
        'lemon', 'mango', 'egg', 'eggs'
    ]) and not has_any(['sauce', 'ketchup', 'biscuit', 'chips', 'pickle', 'soap', 'shampoo', 'drink', 'syrup', 'egg box', 'crush', 'sun crush']):
        return 'Fresh Produce, Eggs & Dried Fish'

    return 'General Grocery & Staples'

if __name__ == '__main__':
    with open('products_catalog.json', 'r', encoding='utf-8') as f:
        prods = json.load(f)

    counts = Counter()
    for p in prods:
        cat = classify_product(p['title'])
        counts[cat] += 1

    print(f"Total products: {len(prods)}")
    for c, n in counts.most_common():
        print(f"  {n:5d} -> {c}")
