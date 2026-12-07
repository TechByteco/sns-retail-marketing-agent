/**
 * RANI HYPER MARKET — SEQUENTIAL AUTOMATIC FESTIVAL ENGINE
 * Auto-rotates sequentially across 33 Tamil Nadu & National festivals using real calendar dates (2025-2028+).
 * Zero manual editing needed when a festival ends — automatically advances to the next upcoming festival.
 */
(function (root) {
  const RANI_FESTIVAL_SEQUENCE = [
  {
    "id": "new_year_day",
    "name": "New Year's Day Celebration",
    "tamilName": "ஆங்கில புத்தாண்டு கொண்டாட்டம்",
    "shortLabel": "New Year",
    "icon": "🎆",
    "gradient": "from-indigo-900 via-purple-800 to-slate-900",
    "tier": "High",
    "rule": "Gregorian Fixed (January 1st)",
    "surgePercent": "+45%",
    "description": "Midnight countdown parties and family gatherings. Peak rush for Plum Cakes, Confectionery, Fresh Dairy Butter, Soft Drinks, Potato Chips, and Savouries.",
    "stockingAdvice": "Stock refrigerated soft drinks and multi-pack snacks near entrance. Pre-book packaged cakes from Madurai bakeries.",
    "keyCategories": [
      "Bakery Cakes & Pastries",
      "Soft Drinks & Sodas",
      "Biscuits & Cookies",
      "Chocolates & Gift Boxes",
      "Snacks & Namkeen"
    ],
    "keywords": [
      "cake",
      "chocolate",
      "dairy milk",
      "biscuit",
      "snack",
      "chips",
      "soft drink",
      "coke",
      "pepsi",
      "sprite",
      "butter",
      "cheese",
      "egg",
      "dry fruit",
      "cashew",
      "badam"
    ],
    "dates": {
      "2025": {
        "date": "2025-01-01",
        "start": "2024-12-30",
        "end": "2025-01-02",
        "cutoff": null
      },
      "2026": {
        "date": "2026-01-01",
        "start": "2025-12-30",
        "end": "2026-01-02",
        "cutoff": "2025-12-26"
      },
      "2027": {
        "date": "2027-01-01",
        "start": "2026-12-30",
        "end": "2027-01-02",
        "cutoff": "2026-12-26"
      },
      "2028": {
        "date": "2028-01-01",
        "start": "2027-12-30",
        "end": "2028-01-02",
        "cutoff": "2027-12-26"
      }
    }
  },
  {
    "id": "bhogi_festival",
    "name": "Bhogi Festival (Pre-Pongal Cleaning)",
    "tamilName": "போகி பண்டிகை",
    "shortLabel": "Bhogi",
    "icon": "🔥",
    "gradient": "from-amber-800 via-orange-700 to-stone-900",
    "tier": "Moderate",
    "rule": "Last day of Margazhi month (Jan 13/14)",
    "surgePercent": "+35%",
    "description": "Tradition of discarding old articles and purifying the house. Surges in Camphor, Agarbatti, Sambrani, Bleaching powder, Floor cleaners, and Mops.",
    "stockingAdvice": "Display cleaning supplies and pooja dhoop prominently in the cleaning aisle 4 days prior.",
    "keyCategories": [
      "Camphor & Agarbatti",
      "Floor Cleaners & Disinfectants",
      "Brooms & Mops",
      "Detergents & Soaps",
      "Sambrani & Dhoop"
    ],
    "keywords": [
      "vellam",
      "jaggery",
      "rice",
      "ponni",
      "raw rice",
      "oil",
      "gingelly",
      "surf",
      "harpic",
      "lizol",
      "cleaner",
      "broom",
      "agarbatti",
      "camphor",
      "pooja"
    ],
    "dates": {
      "2025": {
        "date": "2025-01-13",
        "start": "2025-01-11",
        "end": "2025-01-13",
        "cutoff": null
      },
      "2026": {
        "date": "2026-01-14",
        "start": "2026-01-12",
        "end": "2026-01-14",
        "cutoff": "2026-01-08"
      },
      "2027": {
        "date": "2027-01-14",
        "start": "2027-01-12",
        "end": "2027-01-14",
        "cutoff": "2027-01-08"
      },
      "2028": {
        "date": "2028-01-14",
        "start": "2028-01-12",
        "end": "2028-01-14",
        "cutoff": "2028-01-08"
      }
    }
  },
  {
    "id": "pongal_harvest",
    "name": "Thai Pongal (Tamil Harvest Festival)",
    "tamilName": "தைப்பொங்கல் & மகர சங்கராந்தி",
    "shortLabel": "Thai Pongal",
    "icon": "🌾",
    "gradient": "from-emerald-800 via-teal-700 to-amber-700",
    "tier": "Peak (Tamil Mega Festival)",
    "rule": "Thai 1 (Solar Ingress - Jan 14/15)",
    "surgePercent": "+120%",
    "description": "Tamil Nadu's premier harvest celebration. Mandatory customer grocery lists for Raw Rice (Pacharisi), Jaggery (Vellam), Ghee, Cashews, Raisins, Cardamom, Turmeric bunches, and Sugarcane.",
    "stockingAdvice": "Setup a decorated \"Pongal Thirunaal Bazaar\" kiosk. Provide pre-packed 5-in-1 Pongal Ingredient Kits.",
    "keyCategories": [
      "Raw Rice (Pacharisi 5kg/10kg)",
      "Traditional Jaggery (Vellam)",
      "Pure Ghee Jars",
      "Cashews & Raisins",
      "Cardamom & Spices"
    ],
    "keywords": [
      "raw rice",
      "pacharisi",
      "ponni",
      "vellam",
      "jaggery",
      "ghee",
      "cashew",
      "raisin",
      "cardamom",
      "elakkai",
      "moong",
      "paruppu",
      "sugar",
      "milk",
      "butter",
      "gingelly",
      "oil"
    ],
    "dates": {
      "2025": {
        "date": "2025-01-14",
        "start": "2025-01-11",
        "end": "2025-01-16",
        "cutoff": null
      },
      "2026": {
        "date": "2026-01-15",
        "start": "2026-01-12",
        "end": "2026-01-17",
        "cutoff": "2026-01-08"
      },
      "2027": {
        "date": "2027-01-15",
        "start": "2027-01-12",
        "end": "2027-01-17",
        "cutoff": "2027-01-08"
      },
      "2028": {
        "date": "2028-01-15",
        "start": "2028-01-12",
        "end": "2028-01-17",
        "cutoff": "2028-01-08"
      }
    }
  },
  {
    "id": "mattu_kanum_pongal",
    "name": "Mattu & Kanum Pongal (Jallikattu Season)",
    "tamilName": "மாட்டுப்பொங்கல் & காணும் பொங்கல்",
    "shortLabel": "Mattu Pongal",
    "icon": "🐄",
    "gradient": "from-teal-800 via-emerald-700 to-lime-700",
    "tier": "High",
    "rule": "Thai 2 & 3 (Jan 16/17)",
    "surgePercent": "+55%",
    "description": "Theni and Madurai rural bull festival (Jallikattu) and outdoor picnics. Surge in savory snacks, packaged biscuits, disposable paper plates, cold drinks, and chicken biryani spices.",
    "stockingAdvice": "Promote 500g snack jars, mixture packets, and cold bottled drinks near billing counters.",
    "keyCategories": [
      "Murukku & Mixture Snacks",
      "Cold Soft Drinks & Water",
      "Biryani Masala & Spices",
      "Disposable Paper Plates & Cups",
      "Biscuits & Rusks"
    ],
    "keywords": [
      "curd",
      "milk",
      "egg",
      "batter",
      "idli",
      "rice",
      "vellam",
      "snacks",
      "chips",
      "soft drink",
      "juice",
      "ice cream",
      "banana"
    ],
    "dates": {
      "2025": {
        "date": "2025-01-15",
        "start": "2025-01-14",
        "end": "2025-01-17",
        "cutoff": null
      },
      "2026": {
        "date": "2026-01-16",
        "start": "2026-01-15",
        "end": "2026-01-18",
        "cutoff": "2026-01-10"
      },
      "2027": {
        "date": "2027-01-16",
        "start": "2027-01-15",
        "end": "2027-01-18",
        "cutoff": "2027-01-10"
      },
      "2028": {
        "date": "2028-01-16",
        "start": "2028-01-15",
        "end": "2028-01-18",
        "cutoff": "2028-01-10"
      }
    }
  },
  {
    "id": "thai_poosam",
    "name": "Thai Poosam (Palani Padayatra Pilgrim Season)",
    "tamilName": "தைப்பூசம் திருவிழா",
    "shortLabel": "Thai Poosam",
    "icon": "🔱",
    "gradient": "from-amber-700 via-orange-700 to-rose-800",
    "tier": "High",
    "rule": "Thai Pournami with Poosam Nakshatra (Late Jan - Early Feb)",
    "surgePercent": "+50%",
    "description": "Devotees trekking through Theni/Bodi foothills to Palani Murugan temple. Heavy demand for Panchamirtham ingredients: Dates (Pericham), Ghee, Honey, Cardamom, Banana, and Glucose.",
    "stockingAdvice": "Set up an aisle for \"Palani Padayatra Pooja Essentials\" with glucose powder, energy bars, and tender coconut drinks.",
    "keyCategories": [
      "Lion Dates & Dry Fruits",
      "Pure Honey & Ghee",
      "Glucose-D Powders",
      "Camphor & Incense",
      "Aval & Jaggery"
    ],
    "keywords": [
      "ghee",
      "viboothi",
      "camphor",
      "karpooram",
      "agarbatti",
      "pooja",
      "deepam",
      "oil",
      "milk",
      "panchamirtham",
      "honey",
      "dates",
      "banana",
      "sugar",
      "vellam"
    ],
    "dates": {
      "2025": {
        "date": "2025-02-11",
        "start": "2025-02-08",
        "end": "2025-02-12",
        "cutoff": null
      },
      "2026": {
        "date": "2026-02-01",
        "start": "2026-01-29",
        "end": "2026-02-02",
        "cutoff": "2026-01-25"
      },
      "2027": {
        "date": "2027-01-22",
        "start": "2027-01-19",
        "end": "2027-01-23",
        "cutoff": "2027-01-15"
      },
      "2028": {
        "date": "2028-02-10",
        "start": "2028-02-07",
        "end": "2028-02-11",
        "cutoff": "2028-02-03"
      }
    }
  },
  {
    "id": "republic_day_sale",
    "name": "Republic Day Long Weekend Sale",
    "tamilName": "குடியரசு தின சிறப்பு சலுகை",
    "shortLabel": "Republic Sale",
    "icon": "🇮🇳",
    "gradient": "from-orange-700 via-emerald-800 to-slate-900",
    "tier": "Moderate-High",
    "rule": "National Fixed (January 26th)",
    "surgePercent": "+40%",
    "description": "3-day long weekend grocery restocking. Families purchase value packs of Atta, Sunflower oil, washing powders, and breakfast grains.",
    "stockingAdvice": "Offer \"Tricolor Grocery Combos\" (Rice + Dal + Ghee) with bundled discounts.",
    "keyCategories": [
      "Wheat Atta (5kg/10kg)",
      "Sunflower Cooking Oil (5L)",
      "Detergent Value Packs",
      "Tea & Coffee Jars"
    ],
    "keywords": [
      "rice",
      "oil",
      "surf",
      "ariel",
      "soap",
      "biscuit",
      "tea",
      "coffee",
      "chocolate",
      "snacks",
      "juice"
    ],
    "dates": {
      "2025": {
        "date": "2025-01-26",
        "start": "2025-01-24",
        "end": "2025-01-27",
        "cutoff": null
      },
      "2026": {
        "date": "2026-01-26",
        "start": "2026-01-24",
        "end": "2026-01-27",
        "cutoff": "2026-01-20"
      },
      "2027": {
        "date": "2027-01-26",
        "start": "2027-01-24",
        "end": "2027-01-27",
        "cutoff": "2027-01-20"
      },
      "2028": {
        "date": "2028-01-26",
        "start": "2028-01-24",
        "end": "2028-01-27",
        "cutoff": "2028-01-20"
      }
    }
  },
  {
    "id": "valentines_snack_week",
    "name": "Valentine's & Youth Snacking Week",
    "tamilName": "காதலர் தின இனிப்பு & சாக்லேட் ஸ்பெஷல்",
    "shortLabel": "Treats Week",
    "icon": "💝",
    "gradient": "from-rose-700 via-pink-600 to-red-700",
    "tier": "Moderate",
    "rule": "Gregorian Fixed (February 7–14)",
    "surgePercent": "+35%",
    "description": "High impulse sales for premium boxed chocolates, imported biscuits, cookies, gifting dry fruits, and scented body sprays.",
    "stockingAdvice": "Display heart-shaped confectionery and Ferrero Rocher towers near POS counter checkout.",
    "keyCategories": [
      "Cadbury & Nestle Chocolates",
      "Ferrero Rocher & Premium Packs",
      "Dry Fruits Gift Tins",
      "Deodorants & Perfumes"
    ],
    "keywords": [
      "chocolate",
      "dairy milk",
      "kitkat",
      "ferrero",
      "cake",
      "biscuit",
      "dark fantasy",
      "oreo",
      "ice cream",
      "juice",
      "perfume",
      "deo"
    ],
    "dates": {
      "2025": {
        "date": "2025-02-14",
        "start": "2025-02-10",
        "end": "2025-02-15",
        "cutoff": null
      },
      "2026": {
        "date": "2026-02-14",
        "start": "2026-02-10",
        "end": "2026-02-15",
        "cutoff": "2026-02-06"
      },
      "2027": {
        "date": "2027-02-14",
        "start": "2027-02-10",
        "end": "2027-02-15",
        "cutoff": "2027-02-06"
      },
      "2028": {
        "date": "2028-02-14",
        "start": "2028-02-10",
        "end": "2028-02-15",
        "cutoff": "2028-02-06"
      }
    }
  },
  {
    "id": "maha_shivaratri",
    "name": "Maha Shivaratri (All-Night Fasting & Vigil)",
    "tamilName": "மகா சிவராத்திரி விரதம்",
    "shortLabel": "Shivaratri",
    "icon": "🕉️",
    "gradient": "from-slate-900 via-indigo-900 to-purple-900",
    "tier": "High",
    "rule": "Masi Krishna Chaturdashi (Lunisolar shifts Feb–Mar)",
    "surgePercent": "+45%",
    "description": "Devotees fast through the night. Surges in Tender Coconut, Fresh Milk, Curd, Fruits (Bananas, Apples), Aval (Flattened rice), Pure Ghee, and Dheepam lamp oil.",
    "stockingAdvice": "Ensure fresh milk deliveries arrive twice on Shivaratri morning and afternoon. Stock extra Dheepam oil.",
    "keyCategories": [
      "Milk, Curd & Dairy",
      "Aval / Poha & Honey",
      "Fresh Fruits & Coconuts",
      "Pooja Oil & Camphor",
      "Jaggery"
    ],
    "keywords": [
      "milk",
      "curd",
      "honey",
      "ghee",
      "agarbatti",
      "camphor",
      "pooja",
      "dates",
      "badam",
      "cashew",
      "groundnut",
      "pottukadalai",
      "tea",
      "coffee",
      "fruit"
    ],
    "dates": {
      "2025": {
        "date": "2025-02-26",
        "start": "2025-02-25",
        "end": "2025-02-27",
        "cutoff": null
      },
      "2026": {
        "date": "2026-02-15",
        "start": "2026-02-14",
        "end": "2026-02-16",
        "cutoff": "2026-02-10"
      },
      "2027": {
        "date": "2027-03-06",
        "start": "2027-03-05",
        "end": "2027-03-07",
        "cutoff": "2027-03-01"
      },
      "2028": {
        "date": "2028-02-24",
        "start": "2028-02-23",
        "end": "2028-02-25",
        "cutoff": "2028-02-18"
      }
    }
  },
  {
    "id": "thai_masi_weddings",
    "name": "Thai & Masi Subha Muhurtham Wedding Season",
    "tamilName": "தை - மாசி சுப முகூர்த்த திருமண சீசன்",
    "shortLabel": "Muhurtham",
    "icon": "💐",
    "gradient": "from-rose-800 via-amber-700 to-orange-800",
    "tier": "Very High",
    "rule": "Auspicious Tamil Marriage Muhurtham dates in Thai & Masi",
    "surgePercent": "+65%",
    "description": "Bulk caterer and wedding house orders. Customers buy 25kg Sona Masoori/Basmati bags, 15L Cooking oil tins, 50kg Sugar sacks, and bulk spices.",
    "stockingAdvice": "Offer direct delivery to marriage halls in Bodinayakanur. Stock extra 25kg rice sacks in warehouse.",
    "keyCategories": [
      "25kg Rice Sacks",
      "15L Oil Tins",
      "50kg Sugar Bags",
      "Toor Dal Sacks (30kg)",
      "Whole Spices Quintals"
    ],
    "keywords": [
      "rice",
      "basmati",
      "ghee",
      "oil",
      "sunflower",
      "sugar",
      "egg",
      "curd",
      "milk",
      "paruppu",
      "dhall",
      "cashew",
      "badam",
      "masala"
    ],
    "dates": {
      "2025": {
        "date": "2025-02-20",
        "start": "2025-02-14",
        "end": "2025-02-28",
        "cutoff": null
      },
      "2026": {
        "date": "2026-02-18",
        "start": "2026-02-12",
        "end": "2026-02-26",
        "cutoff": "2026-02-05"
      },
      "2027": {
        "date": "2027-02-22",
        "start": "2027-02-15",
        "end": "2027-02-28",
        "cutoff": "2027-02-10"
      },
      "2028": {
        "date": "2028-02-18",
        "start": "2028-02-10",
        "end": "2028-02-25",
        "cutoff": "2028-02-05"
      }
    }
  },
  {
    "id": "holi_festival",
    "name": "Holi Festival Celebration",
    "tamilName": "ஹோலி பண்டிகை",
    "shortLabel": "Holi Deals",
    "icon": "🎨",
    "gradient": "from-fuchsia-700 via-purple-600 to-amber-600",
    "tier": "Moderate",
    "rule": "Phalguna Purnima (Shifts March)",
    "surgePercent": "+35%",
    "description": "Sweets preparation and cold beverages. High demand for Maida, Rava, Sugar, Khoya, Ghee, Thandai nuts, Cold drinks, and snack savouries.",
    "stockingAdvice": "Stock sweet-making ingredients and colorful fruit drinks.",
    "keyCategories": [
      "Maida & Rava",
      "Sugar & Ghee",
      "Dry Fruits for Thandai",
      "Fruit Syrups & Cold Drinks"
    ],
    "keywords": [
      "juice",
      "maaza",
      "frooti",
      "cold drink",
      "chips",
      "snacks",
      "sweets",
      "sugar",
      "ghee",
      "soap",
      "shampoo",
      "face wash",
      "lotion"
    ],
    "dates": {
      "2025": {
        "date": "2025-03-14",
        "start": "2025-03-12",
        "end": "2025-03-15",
        "cutoff": null
      },
      "2026": {
        "date": "2026-03-03",
        "start": "2026-03-01",
        "end": "2026-03-04",
        "cutoff": "2026-02-25"
      },
      "2027": {
        "date": "2027-03-22",
        "start": "2027-03-20",
        "end": "2027-03-23",
        "cutoff": "2027-03-15"
      },
      "2028": {
        "date": "2028-03-11",
        "start": "2028-03-09",
        "end": "2028-03-12",
        "cutoff": "2028-03-04"
      }
    }
  },
  {
    "id": "ugadi_telugu_new_year",
    "name": "Ugadi (Telugu / Kannada New Year)",
    "tamilName": "யுகாதி புத்தாண்டு திருநாள்",
    "shortLabel": "Ugadi",
    "icon": "🥭",
    "gradient": "from-amber-700 via-lime-700 to-emerald-800",
    "tier": "Moderate-High",
    "rule": "Chaitra Shukla Pratipada (Lunisolar shifts late March - early April)",
    "surgePercent": "+45%",
    "description": "Widely celebrated across Theni/Bodi border communities. Demand for Raw Mangoes, Neem flowers, Traditional Jaggery, Tamarind, and Payasam ingredients for Ugadi Pachadi.",
    "stockingAdvice": "Procure authentic organic jaggery blocks and fresh raw mango crates from local Theni orchards.",
    "keyCategories": [
      "Organic Jaggery / Nattu Sakkarai",
      "Tamarind / Puli 500g",
      "Raw Mangoes",
      "Vermicelli Semiya & Payasam Dal"
    ],
    "keywords": [
      "jaggery",
      "vellam",
      "tamarind",
      "puli",
      "raw rice",
      "chana",
      "dhall",
      "ghee",
      "oil",
      "masala",
      "pooja",
      "mango"
    ],
    "dates": {
      "2025": {
        "date": "2025-03-30",
        "start": "2025-03-28",
        "end": "2025-03-31",
        "cutoff": null
      },
      "2026": {
        "date": "2026-03-19",
        "start": "2026-03-17",
        "end": "2026-03-20",
        "cutoff": "2026-03-13"
      },
      "2027": {
        "date": "2027-04-07",
        "start": "2027-04-05",
        "end": "2027-04-08",
        "cutoff": "2027-04-01"
      },
      "2028": {
        "date": "2028-03-27",
        "start": "2028-03-25",
        "end": "2028-03-28",
        "cutoff": "2028-03-20"
      }
    }
  },
  {
    "id": "panguni_uthiram",
    "name": "Panguni Uthiram Divine Marriage Festival",
    "tamilName": "பங்குனி உத்திரம் திருக்கல்யாணம்",
    "shortLabel": "Panguni Uthiram",
    "icon": "🌸",
    "gradient": "from-orange-700 via-rose-700 to-amber-700",
    "tier": "High",
    "rule": "Panguni Pournami with Uthiram Nakshatra (Late March / Early April)",
    "surgePercent": "+55%",
    "description": "Divine marriage day observed across Murugan and Shiva temples. Massive demand for community feast groceries: Ponni Rice, Sambar Dal, Tamarind, Sunflower Oil, Ghee, and Semiya Payasam.",
    "stockingAdvice": "Engage local temple trust coordinators for advance wholesale supply orders.",
    "keyCategories": [
      "Ponni Boiled Rice (25kg)",
      "Toor Dal (10kg)",
      "Refined Sunflower Oil (15L)",
      "Payasam Semiya & Cashews"
    ],
    "keywords": [
      "viboothi",
      "camphor",
      "agarbatti",
      "pooja",
      "deepam",
      "oil",
      "milk",
      "jaggery",
      "pacharisi",
      "ghee",
      "juice"
    ],
    "dates": {
      "2025": {
        "date": "2025-04-11",
        "start": "2025-04-09",
        "end": "2025-04-12",
        "cutoff": null
      },
      "2026": {
        "date": "2026-03-31",
        "start": "2026-03-29",
        "end": "2026-04-01",
        "cutoff": "2026-03-25"
      },
      "2027": {
        "date": "2027-04-20",
        "start": "2027-04-18",
        "end": "2027-04-21",
        "cutoff": "2027-04-14"
      },
      "2028": {
        "date": "2028-04-09",
        "start": "2028-04-07",
        "end": "2028-04-10",
        "cutoff": "2028-04-02"
      }
    }
  },
  {
    "id": "tamil_new_year",
    "name": "Tamil New Year (Puthandu / Chithirai 1)",
    "tamilName": "தமிழ் புத்தாண்டு (சித்திரை 1)",
    "shortLabel": "Puthandu",
    "icon": "🌿",
    "gradient": "from-emerald-800 via-green-700 to-amber-700",
    "tier": "Very High",
    "rule": "Solar Calendar Fixed (April 14th)",
    "surgePercent": "+60%",
    "description": "Chithirai Puthandu feast across every household. Mandatory preparation of Maanga Pachadi (sweet, sour, bitter, spicy taste), vadai, payasam, raw mangoes, neem flower, and new year pooja provisions.",
    "stockingAdvice": "Bundle \"Puthandu Mangala Kit\" (Mango + Jaggery + Red Chilli + Tamarind + Payasam Semiya).",
    "keyCategories": [
      "Raw Mangoes & Jaggery",
      "Payasam Semiya & Ghee",
      "Raw Rice & Moong Dal",
      "Pooja Oil & Camphor",
      "New Year Sweets"
    ],
    "keywords": [
      "rice",
      "jaggery",
      "vellam",
      "paruppu",
      "ghee",
      "appalam",
      "papad",
      "cashew",
      "raisin",
      "cardamom",
      "milk",
      "pooja",
      "camphor"
    ],
    "dates": {
      "2025": {
        "date": "2025-04-14",
        "start": "2025-04-12",
        "end": "2025-04-15",
        "cutoff": null
      },
      "2026": {
        "date": "2026-04-14",
        "start": "2026-04-12",
        "end": "2026-04-15",
        "cutoff": "2026-04-08"
      },
      "2027": {
        "date": "2027-04-14",
        "start": "2027-04-12",
        "end": "2027-04-15",
        "cutoff": "2027-04-08"
      },
      "2028": {
        "date": "2028-04-14",
        "start": "2028-04-12",
        "end": "2028-04-15",
        "cutoff": "2028-04-08"
      }
    }
  },
  {
    "id": "easter_good_friday",
    "name": "Good Friday & Easter Sunday",
    "tamilName": "புனித வெள்ளி & ஈஸ்டர் பண்டிகை",
    "shortLabel": "Easter",
    "icon": "🐣",
    "gradient": "from-violet-800 via-indigo-700 to-sky-700",
    "tier": "Moderate-High",
    "rule": "Christian Lunar Calendar (March / April)",
    "surgePercent": "+45%",
    "description": "Post-lent festive feast. High sales of Rich Plum Cakes, Eggs, Poultry seasonings, Bread, Butter, Chocolates, and breakfast essentials.",
    "stockingAdvice": "Stock extra bakery cakes and poultry masalas.",
    "keyCategories": [
      "Bakery Cakes & Bread",
      "Fresh Farm Eggs (Trays)",
      "Chicken/Mutton Masalas",
      "Butter & Cream",
      "Confectionery"
    ],
    "keywords": [
      "egg",
      "cake",
      "chocolate",
      "butter",
      "maida",
      "sugar",
      "milk",
      "bread",
      "wine",
      "juice",
      "biscuit",
      "masala"
    ],
    "dates": {
      "2025": {
        "date": "2025-04-20",
        "start": "2025-04-18",
        "end": "2025-04-21",
        "cutoff": null
      },
      "2026": {
        "date": "2026-04-05",
        "start": "2026-04-03",
        "end": "2026-04-06",
        "cutoff": "2026-03-30"
      },
      "2027": {
        "date": "2027-03-28",
        "start": "2027-03-26",
        "end": "2027-03-29",
        "cutoff": "2027-03-22"
      },
      "2028": {
        "date": "2028-04-16",
        "start": "2028-04-14",
        "end": "2028-04-17",
        "cutoff": "2028-04-08"
      }
    }
  },
  {
    "id": "chithirai_thiruvizha",
    "name": "Chithirai Thiruvizha (Madurai & Theni)",
    "tamilName": "சித்திரைத் திருவிழா & கள்ளழகர் ஆற்றில் இறங்குதல்",
    "shortLabel": "Chithirai",
    "icon": "👑",
    "gradient": "from-amber-800 via-red-700 to-orange-700",
    "tier": "Very High",
    "rule": "Chithirai Pournami (Late April / Early May)",
    "surgePercent": "+70%",
    "description": "10-day world-renowned cultural festival. Millions gather in Madurai and Theni belt. Massive demand for Bottled Water, Buttermilk, Cold drinks, Biscuits, Glucose, and ready-to-eat travel snacks.",
    "stockingAdvice": "Stock 100+ cases of 1L mineral water and buttermilk cartons. Keep beverage chillers at maximum cooling.",
    "keyCategories": [
      "Mineral Water Bottles (1L/2L)",
      "Spiced Buttermilk (Mor) & Curd",
      "Cold Carbonated Beverages",
      "Glucose & Energy Powders",
      "Packaged Biscuits"
    ],
    "keywords": [
      "buttermilk",
      "lassi",
      "juice",
      "rose milk",
      "badam",
      "rice",
      "oil",
      "pooja",
      "agarbatti",
      "camphor",
      "ice cream",
      "water"
    ],
    "dates": {
      "2025": {
        "date": "2025-05-09",
        "start": "2025-05-05",
        "end": "2025-05-12",
        "cutoff": null
      },
      "2026": {
        "date": "2026-04-29",
        "start": "2026-04-25",
        "end": "2026-05-02",
        "cutoff": "2026-04-20"
      },
      "2027": {
        "date": "2027-05-18",
        "start": "2027-05-14",
        "end": "2027-05-21",
        "cutoff": "2027-05-10"
      },
      "2028": {
        "date": "2028-05-06",
        "start": "2028-05-04",
        "end": "2028-05-08",
        "cutoff": "2028-04-28"
      }
    }
  },
  {
    "id": "summer_cool_beverage_surge",
    "name": "Peak Agni Nakshatram Summer Surge",
    "tamilName": "அக்னி நட்சத்திர கோடைக்கால குளிர்பானங்கள்",
    "shortLabel": "Summer Cool",
    "icon": "☀️",
    "gradient": "from-orange-600 via-amber-600 to-cyan-700",
    "tier": "Very High",
    "rule": "Month of May (Peak Summer Heat in Theni District)",
    "surgePercent": "+65%",
    "description": "Scorching summer heat in Bodinayakanur foothills. Continuous demand for Thick Curd, Buttermilk, Ice cream mixes, Glucose-D, Rasna, Rooh Afza, Sabja seeds, Nannari sharbat, and Cold beverages.",
    "stockingAdvice": "Maintain double inventory of Curd and Buttermilk. Set up an \"Agni Nakshatram Coolers\" section.",
    "keyCategories": [
      "Thick Curd & Fresh Buttermilk",
      "Nannari & Rose Milk Syrups",
      "Sabja Seeds & Gond Katira",
      "Ice Cream Mixes & Squashes",
      "Chilled Cold Drinks"
    ],
    "keywords": [
      "juice",
      "maaza",
      "frooti",
      "slice",
      "sprite",
      "coke",
      "pepsi",
      "bovonto",
      "lassi",
      "buttermilk",
      "ice cream",
      "tang",
      "rasna",
      "glucon",
      "glucose",
      "nannari",
      "sharbat",
      "curd",
      "talc"
    ],
    "dates": {
      "2025": {
        "date": "2025-05-15",
        "start": "2025-05-04",
        "end": "2025-05-28",
        "cutoff": null
      },
      "2026": {
        "date": "2026-05-15",
        "start": "2026-05-04",
        "end": "2026-05-28",
        "cutoff": "2026-04-28"
      },
      "2027": {
        "date": "2027-05-15",
        "start": "2027-05-04",
        "end": "2027-05-28",
        "cutoff": "2027-04-28"
      },
      "2028": {
        "date": "2028-05-15",
        "start": "2028-05-01",
        "end": "2028-05-31",
        "cutoff": "2028-04-28"
      }
    }
  },
  {
    "id": "mariamman_koozh_thiruvizha",
    "name": "Theni & Bodi Mariamman Temple Koozh Thiruvizha",
    "tamilName": "மாரியம்மன் கூழ் திருவிழா",
    "shortLabel": "Thiruvizha",
    "icon": "🏛️",
    "gradient": "from-red-800 via-orange-700 to-amber-700",
    "tier": "High",
    "rule": "Vaikasi month Tuesday/Friday festival in Theni/Bodi",
    "surgePercent": "+55%",
    "description": "Devotees brew and distribute holy herbal porridge (Koozh). Immense demand for Ragi (Kezhvaragu) flour, Chinna Vengayam (Small onions), Green chillies, Thick curd, Salt, and Lemons.",
    "stockingAdvice": "Stock 25kg sacks of Ragi flour and crates of local small onions.",
    "keyCategories": [
      "Ragi / Kezhvaragu Flour (500g & 1kg)",
      "Chinna Vengayam (Small Onions)",
      "Green Chillies & Lemons",
      "Thick Curd & Buttermilk",
      "Rock Salt (Kal Uppu)"
    ],
    "keywords": [
      "ragi",
      "kambu",
      "curd",
      "buttermilk",
      "onion",
      "chilli",
      "salt",
      "pooja",
      "camphor",
      "manjal",
      "turmeric",
      "lemon",
      "neem"
    ],
    "dates": {
      "2025": {
        "date": "2025-05-18",
        "start": "2025-05-16",
        "end": "2025-05-20",
        "cutoff": null
      },
      "2026": {
        "date": "2026-05-17",
        "start": "2026-05-15",
        "end": "2026-05-19",
        "cutoff": "2026-05-10"
      },
      "2027": {
        "date": "2027-05-19",
        "start": "2027-05-17",
        "end": "2027-05-21",
        "cutoff": "2027-05-12"
      },
      "2028": {
        "date": "2028-05-17",
        "start": "2028-05-15",
        "end": "2028-05-19",
        "cutoff": "2028-05-10"
      }
    }
  },
  {
    "id": "school_reopening_rush",
    "name": "School & College Reopening Rush",
    "tamilName": "பள்ளி திறப்பு & லஞ்ச் பாக்ஸ் சீசன்",
    "shortLabel": "Back to School",
    "icon": "🎒",
    "gradient": "from-blue-800 via-indigo-700 to-emerald-700",
    "tier": "High",
    "rule": "First two weeks of June (TN Academic Calendar)",
    "surgePercent": "+50%",
    "description": "Schools reopen across Tamil Nadu. Mothers stock lunchbox snacks: Biscuits (Marie Gold, Parle-G, Good Day), Health malt drinks (Horlicks, Boost, Complan), Jam, Cheese, Noodles, and Juice tetrapaks.",
    "stockingAdvice": "Create a dedicated \"Back to School Lunchbox Station\" with buy-2-get-1 offers on snacks.",
    "keyCategories": [
      "Biscuits, Cookies & Cream",
      "Health Drinks (Horlicks, Boost)",
      "Maggi & Instant Noodles",
      "Kissan Jam & Cheese Spreads",
      "Juice Tetrapaks"
    ],
    "keywords": [
      "note",
      "notebook",
      "pen",
      "pencil",
      "eraser",
      "sharpener",
      "scale",
      "crayons",
      "tiffin",
      "bottle",
      "biscuit",
      "horlicks",
      "boost",
      "noodle",
      "jam",
      "bread"
    ],
    "dates": {
      "2025": {
        "date": "2025-06-04",
        "start": "2025-06-01",
        "end": "2025-06-12",
        "cutoff": null
      },
      "2026": {
        "date": "2026-06-05",
        "start": "2026-06-01",
        "end": "2026-06-12",
        "cutoff": "2026-05-28"
      },
      "2027": {
        "date": "2027-06-06",
        "start": "2027-06-01",
        "end": "2027-06-12",
        "cutoff": "2027-05-28"
      },
      "2028": {
        "date": "2028-06-05",
        "start": "2028-06-01",
        "end": "2028-06-10",
        "cutoff": "2028-05-28"
      }
    }
  },
  {
    "id": "bakrid_eid",
    "name": "Bakrid (Eid al-Adha Grand Feast)",
    "tamilName": "பக்ரீத் பெருநாள் பிரியாணி & விருந்து",
    "shortLabel": "Bakrid Feast",
    "icon": "🌙",
    "gradient": "from-emerald-900 via-teal-800 to-cyan-900",
    "tier": "Very High",
    "rule": "Dhul Hijjah 10 (Lunar calendar shifts ~11 days earlier each solar year)",
    "surgePercent": "+65%",
    "description": "Community feast and family gatherings. Massive sales of India Gate Basmati Rice (5kg bags), Pure Ghee, Whole Biryani spices, Vermicelli (Semiya), Sugar, and Dry fruits.",
    "stockingAdvice": "Display 5kg Basmati Rice bags and Ghee jars side-by-side with whole spices bundles.",
    "keyCategories": [
      "Basmati Rice (India Gate, Daawat 5kg)",
      "Pure Cow Ghee (1L & 500ml)",
      "Whole Biryani Spices (Bay leaf, Star anise)",
      "Roasted Vermicelli & Sugar",
      "Cashews, Almonds & Kismis"
    ],
    "keywords": [
      "basmati",
      "biryani",
      "biriyani",
      "ghee",
      "oil",
      "cashew",
      "badam",
      "dates",
      "vermicelli",
      "semia",
      "cardamom",
      "clove",
      "cinnamon",
      "masala",
      "milk",
      "curd",
      "sugar"
    ],
    "dates": {
      "2025": {
        "date": "2025-06-07",
        "start": "2025-06-04",
        "end": "2025-06-08",
        "cutoff": null
      },
      "2026": {
        "date": "2026-05-27",
        "start": "2026-05-24",
        "end": "2026-05-28",
        "cutoff": "2026-05-20"
      },
      "2027": {
        "date": "2027-05-16",
        "start": "2027-05-13",
        "end": "2027-05-17",
        "cutoff": "2027-05-09"
      },
      "2028": {
        "date": "2028-05-05",
        "start": "2028-05-03",
        "end": "2028-05-06",
        "cutoff": "2028-04-28"
      }
    }
  },
  {
    "id": "aadi_month_kickoff",
    "name": "Aadi Month Kickoff (Aadi 1st)",
    "tamilName": "ஆடி மாத தொடக்கம் (ஆடி 1)",
    "shortLabel": "Aadi 1st",
    "icon": "🪔",
    "gradient": "from-amber-800 via-orange-700 to-rose-800",
    "tier": "High",
    "rule": "Aadi 1 (Solar ingress - July 16/17)",
    "surgePercent": "+45%",
    "description": "Marks the start of the monsoon & spiritual discount season in Tamil Nadu. Families buy തേங்காய் பால் (coconut milk) pongal items, jaggery, raw rice, and lighting oils.",
    "stockingAdvice": "Launch \"Aadi Discount Thiruvizha\" banners and storewide offers.",
    "keyCategories": [
      "Pacharisi Raw Rice",
      "Jaggery & Coconut",
      "Dheepam Lamp Oil",
      "Sesame Oil",
      "Pooja Items"
    ],
    "keywords": [
      "sesame",
      "gingelly",
      "vellam",
      "jaggery",
      "thengai",
      "coconut",
      "pottukadalai",
      "rice",
      "ghee",
      "pooja",
      "agarbatti",
      "camphor"
    ],
    "dates": {
      "2025": {
        "date": "2025-07-16",
        "start": "2025-07-15",
        "end": "2025-07-18",
        "cutoff": null
      },
      "2026": {
        "date": "2026-07-17",
        "start": "2026-07-15",
        "end": "2026-07-18",
        "cutoff": "2026-07-10"
      },
      "2027": {
        "date": "2027-07-17",
        "start": "2027-07-15",
        "end": "2027-07-18",
        "cutoff": "2027-07-10"
      },
      "2028": {
        "date": "2028-07-16",
        "start": "2028-07-15",
        "end": "2028-07-18",
        "cutoff": "2028-07-10"
      }
    }
  },
  {
    "id": "aadi_velli_pooja",
    "name": "Aadi Velli (Aadi Friday Goddess Poojas)",
    "tamilName": "ஆடி வெள்ளி அம்மன் பூஜைகள் (5 வாரங்கள்)",
    "shortLabel": "Aadi Velli",
    "icon": "🌺",
    "gradient": "from-rose-800 via-red-700 to-amber-700",
    "tier": "High",
    "rule": "All Fridays of the Tamil month Aadi (July 17 – August 16)",
    "surgePercent": "+50%",
    "description": "Women worship Goddess Amman on all 5 Fridays. Surges in Sakkarai Pongal rice, Traditional Jaggery, Dheepam lamp oil, Kumkum, Turmeric, Coconuts, Lemons, and Pure Ghee.",
    "stockingAdvice": "Ensure pooja oil and jaggery racks are refilled every Thursday afternoon ahead of Friday morning rushes.",
    "keyCategories": [
      "Dheepam Lamp Oil & Sesame Oil",
      "Traditional Jaggery (Vellam)",
      "Raw Rice & Moong Dal",
      "Pure Ghee & Camphor",
      "Kumkum & Turmeric"
    ],
    "keywords": [
      "deepam",
      "dheepam",
      "oil",
      "camphor",
      "agarbatti",
      "kumkum",
      "manjal",
      "turmeric",
      "milk",
      "sugar",
      "ghee",
      "pooja",
      "sambrani",
      "lemon"
    ],
    "dates": {
      "2025": {
        "date": "2025-07-25",
        "start": "2025-07-24",
        "end": "2025-08-15",
        "cutoff": null
      },
      "2026": {
        "date": "2026-07-24",
        "start": "2026-07-23",
        "end": "2026-08-14",
        "cutoff": "2026-07-18"
      },
      "2027": {
        "date": "2027-07-23",
        "start": "2027-07-22",
        "end": "2027-08-13",
        "cutoff": "2027-07-18"
      },
      "2028": {
        "date": "2028-07-21",
        "start": "2028-07-19",
        "end": "2028-07-22",
        "cutoff": "2028-07-15"
      }
    }
  },
  {
    "id": "aadi_18_perukku",
    "name": "Aadi 18 Perukku (River Feast & 5 Variety Rice)",
    "tamilName": "ஆடிப்பெருக்கு 18ம் பெருக்கு & சித்ரான்ன விருந்து",
    "shortLabel": "Aadi 18",
    "icon": "🌊",
    "gradient": "from-cyan-800 via-teal-700 to-emerald-800",
    "tier": "Very High",
    "rule": "Aadi 18 (Solar Calendar - Fixed Aug 2/3)",
    "surgePercent": "+65%",
    "description": "River reverence and picnic feast. Families prepare 5 types of rice: Lemon rice, Coconut rice, Puliyodharai (Tamarind rice), Curd rice, and Sakkarai pongal. Surge in Ponni rice, Appalam, Sesame, and Ghee.",
    "stockingAdvice": "Set up \"Chitrannam Essentials Basket\" (Tamarind + Lemons + Peanuts + Mustard + Appalam).",
    "keyCategories": [
      "Ponni Boiled Rice (5kg & 25kg)",
      "Appalam (Crispy papads)",
      "Peanuts & Sesame Seeds",
      "Puliyodharai Paste & Masala",
      "Ghee & Gingelly Oil"
    ],
    "keywords": [
      "rice",
      "ponni",
      "tamarind",
      "puli",
      "lemon",
      "curd",
      "coconut",
      "groundnut",
      "sesame",
      "vellam",
      "appalam",
      "ghee",
      "mustard",
      "curry"
    ],
    "dates": {
      "2025": {
        "date": "2025-08-03",
        "start": "2025-08-01",
        "end": "2025-08-04",
        "cutoff": null
      },
      "2026": {
        "date": "2026-08-03",
        "start": "2026-08-01",
        "end": "2026-08-04",
        "cutoff": "2026-07-28"
      },
      "2027": {
        "date": "2027-08-03",
        "start": "2027-08-01",
        "end": "2027-08-04",
        "cutoff": "2027-07-28"
      },
      "2028": {
        "date": "2028-08-02",
        "start": "2028-08-01",
        "end": "2028-08-04",
        "cutoff": "2028-07-26"
      }
    }
  },
  {
    "id": "independence_day_sale",
    "name": "Independence Day Freedom Mega Sale",
    "tamilName": "சுதந்திர தின மெகா ஆஃபர் விழா",
    "shortLabel": "Freedom Sale",
    "icon": "🇮🇳",
    "gradient": "from-orange-700 via-emerald-800 to-indigo-900",
    "tier": "High",
    "rule": "National Fixed (August 15th)",
    "surgePercent": "+55%",
    "description": "Long weekend pantry stocking. Heavy volume in household essentials: Atta, Sunflower oil, Pulses, Soaps, Washing detergents, and Tea/Coffee.",
    "stockingAdvice": "Run aggressive multi-pack deals (Buy 2 Get 1, Combo Packs) to drive turnover.",
    "keyCategories": [
      "Sunflower Oil 5L Cans",
      "Wheat Atta 10kg",
      "Toor Dal 5kg",
      "Surf Excel 5kg",
      "Tata Tea Gold 500g"
    ],
    "keywords": [
      "rice",
      "oil",
      "biscuit",
      "chocolate",
      "chips",
      "surf",
      "soap",
      "tea",
      "coffee",
      "noodle",
      "sweets"
    ],
    "dates": {
      "2025": {
        "date": "2025-08-15",
        "start": "2025-08-12",
        "end": "2025-08-16",
        "cutoff": null
      },
      "2026": {
        "date": "2026-08-15",
        "start": "2026-08-12",
        "end": "2026-08-16",
        "cutoff": "2026-08-08"
      },
      "2027": {
        "date": "2027-08-15",
        "start": "2027-08-12",
        "end": "2027-08-16",
        "cutoff": "2027-08-08"
      },
      "2028": {
        "date": "2028-08-15",
        "start": "2028-08-12",
        "end": "2028-08-16",
        "cutoff": "2028-08-08"
      }
    }
  },
  {
    "id": "varalakshmi_vratham",
    "name": "Varalakshmi Vratham (Sumangali Pooja)",
    "tamilName": "வரலட்சுமி விரத பூஜை",
    "shortLabel": "Varalakshmi",
    "icon": "🪷",
    "gradient": "from-pink-800 via-rose-700 to-amber-700",
    "tier": "High",
    "rule": "Friday before Shravana Purnima (Lunisolar shifts August)",
    "surgePercent": "+55%",
    "description": "Major festival observed by married women for family prosperity. High sales of Raw rice, Turmeric, Kumkum, Betel leaves, Pooja coconuts, Ghee, Dry fruits, and Sweet boxes.",
    "stockingAdvice": "Prepare pre-packed \"Varalakshmi Thamboolam Pouches\" with turmeric, kumkum, and bangles.",
    "keyCategories": [
      "Pooja Coconuts & Raw Rice",
      "Pure Ghee & Camphor",
      "Cashews, Almonds & Dry Fruits",
      "Saffron & Cardamom",
      "Sweet Boxes & Mithai"
    ],
    "keywords": [
      "pooja",
      "camphor",
      "agarbatti",
      "manjal",
      "kumkum",
      "ghee",
      "vellam",
      "paruppu",
      "chana",
      "sundal",
      "rice",
      "deepam",
      "oil",
      "dhoop"
    ],
    "dates": {
      "2025": {
        "date": "2025-08-08",
        "start": "2025-08-06",
        "end": "2025-08-09",
        "cutoff": null
      },
      "2026": {
        "date": "2026-08-28",
        "start": "2026-08-26",
        "end": "2026-08-29",
        "cutoff": "2026-08-22"
      },
      "2027": {
        "date": "2027-08-13",
        "start": "2027-08-11",
        "end": "2027-08-14",
        "cutoff": "2027-08-07"
      },
      "2028": {
        "date": "2028-08-04",
        "start": "2028-08-02",
        "end": "2028-08-05",
        "cutoff": "2028-07-28"
      }
    }
  },
  {
    "id": "krishna_jayanthi",
    "name": "Sri Krishna Jayanthi (Gokulashtami)",
    "tamilName": "ஸ்ரீ கிருஷ்ண ஜெயந்தி (கோகுலாஷ்டமி)",
    "shortLabel": "Gokulashtami",
    "icon": "🦚",
    "gradient": "from-indigo-800 via-sky-700 to-amber-600",
    "tier": "High",
    "rule": "Shravana Krishna Ashtami with Rohini Nakshatra (Late Aug - Early Sep)",
    "surgePercent": "+60%",
    "description": "Celebrating Lord Krishnas birth. Tradition of preparing Seedai (Uppu & Vella seedai), Murukku, Thattai, and Aval snacks. High demand for Rice flour, Fresh butter (Vennai), Roasted gram, Jaggery, Sesame, and Aval.",
    "stockingAdvice": "Stock authentic seedai/murukku rice flour and fresh white butter in chiller.",
    "keyCategories": [
      "Murukku & Seedai Rice Flour",
      "Fresh White Cooking Butter (Vennai)",
      "Aval / Poha (500g)",
      "Jaggery & Cardamom",
      "Sesame Seeds (Black & White)"
    ],
    "keywords": [
      "butter",
      "curd",
      "milk",
      "aval",
      "poha",
      "murukku",
      "seedai",
      "vellam",
      "ghee",
      "rice flour",
      "besan",
      "oil",
      "pooja",
      "camphor"
    ],
    "dates": {
      "2025": {
        "date": "2025-08-16",
        "start": "2025-08-14",
        "end": "2025-08-17",
        "cutoff": null
      },
      "2026": {
        "date": "2026-09-04",
        "start": "2026-09-02",
        "end": "2026-09-05",
        "cutoff": "2026-08-29"
      },
      "2027": {
        "date": "2027-08-25",
        "start": "2027-08-23",
        "end": "2027-08-26",
        "cutoff": "2027-08-19"
      },
      "2028": {
        "date": "2028-08-13",
        "start": "2028-08-11",
        "end": "2028-08-14",
        "cutoff": "2028-08-07"
      }
    }
  },
  {
    "id": "vinayakar_chaturthi",
    "name": "Vinayakar Chaturthi (Ganesha Festival)",
    "tamilName": "விநாயகர் சதுர்த்தி திருவிழா",
    "shortLabel": "Vinayakar",
    "icon": "🐘",
    "gradient": "from-orange-700 via-amber-700 to-red-800",
    "tier": "Very High",
    "rule": "Avani Shukla Chaturthi (Lunisolar shifts Aug–Sep)",
    "surgePercent": "+75%",
    "description": "Widespread family and public pandal celebrations. Massive demand for Kozhukattai rice flour, traditional Jaggery, Coconuts, Black & White Sesame, Dheepam lamp oil, and Camphor.",
    "stockingAdvice": "Display modak molds, pooja oil bottles, and kozhukattai flour together in entrance foyer.",
    "keyCategories": [
      "Kozhukattai Rice Flour",
      "Traditional Jaggery Blocks",
      "Pooja Lamp Oils & Camphor",
      "Fresh Coconuts",
      "Sesame Seeds & Cardamom"
    ],
    "keywords": [
      "vellam",
      "jaggery",
      "rice flour",
      "mavu",
      "chana",
      "sundal",
      "sesame",
      "coconut",
      "ghee",
      "pooja",
      "camphor",
      "agarbatti",
      "sambrani",
      "deepam"
    ],
    "dates": {
      "2025": {
        "date": "2025-08-27",
        "start": "2025-08-24",
        "end": "2025-08-28",
        "cutoff": null
      },
      "2026": {
        "date": "2026-09-14",
        "start": "2026-09-11",
        "end": "2026-09-15",
        "cutoff": "2026-09-08"
      },
      "2027": {
        "date": "2027-09-04",
        "start": "2027-09-01",
        "end": "2027-09-05",
        "cutoff": "2027-08-28"
      },
      "2028": {
        "date": "2028-08-24",
        "start": "2028-08-22",
        "end": "2028-08-25",
        "cutoff": "2028-08-18"
      }
    }
  },
  {
    "id": "onam_sadhya",
    "name": "Onam Festival (Grand Sadhya Feast)",
    "tamilName": "ஓணம் பண்டிகை சாத்யா விருந்து",
    "shortLabel": "Onam Sadhya",
    "icon": "🚤",
    "gradient": "from-emerald-800 via-lime-700 to-amber-600",
    "tier": "High",
    "rule": "Chingam month Thiruvonam (Late Aug / Early Sep)",
    "surgePercent": "+55%",
    "description": "Prominent across Kerala-border Theni/Bodi communities. Surge in Kerala Matta Rice, Coconut Oil, Banana Chips, Semiya Payasam, Jaggery sharkara upperi, and Pappadams.",
    "stockingAdvice": "Stock authentic Kera / KPL Coconut oil and Palada payasam mix packets.",
    "keyCategories": [
      "Kerala Matta Rice",
      "Pure Coconut Cooking Oil",
      "Banana Chips & Sharkara Upperi",
      "Palada Payasam Mix",
      "Pappadam"
    ],
    "keywords": [
      "matta",
      "rice",
      "ghee",
      "vellam",
      "jaggery",
      "cashew",
      "raisin",
      "cardamom",
      "paruppu",
      "coconut",
      "chips",
      "pappadam",
      "payasam",
      "curd",
      "pickle"
    ],
    "dates": {
      "2025": {
        "date": "2025-09-05",
        "start": "2025-09-03",
        "end": "2025-09-06",
        "cutoff": null
      },
      "2026": {
        "date": "2026-08-25",
        "start": "2026-08-23",
        "end": "2026-08-26",
        "cutoff": "2026-08-19"
      },
      "2027": {
        "date": "2027-09-14",
        "start": "2027-09-12",
        "end": "2027-09-15",
        "cutoff": "2027-09-08"
      },
      "2028": {
        "date": "2028-09-02",
        "start": "2028-08-31",
        "end": "2028-09-03",
        "cutoff": "2028-08-26"
      }
    }
  },
  {
    "id": "navaratri_sundal_days",
    "name": "Navaratri 9 Days of Sundal & Golu",
    "tamilName": "நவராத்திரி 9 நாட்கள் கொலு & சுண்டல் பிரசாதம்",
    "shortLabel": "Navaratri",
    "icon": "🌼",
    "gradient": "from-purple-800 via-fuchsia-700 to-amber-600",
    "tier": "Very High",
    "rule": "Purattasi Shukla Pratipada to Navami (Shifts Sep–Oct)",
    "surgePercent": "+60%",
    "description": "Every evening families offer a different legume sundal to Golu visitors. Daily surge in White Chickpeas (Konda kadalai), Green Gram (Pasi payaru), Black Chana, Cowpea (Karamani), Grated coconut, Mustard, Hing, and Red chillies.",
    "stockingAdvice": "Display all 9 sundal pulses together with a sign \"Navaratri 9-Day Sundal Pulses Counter\".",
    "keyCategories": [
      "White Chickpeas (Kabuli Chana)",
      "Green Gram (Pasi Payaru)",
      "Black Chana & Cowpea",
      "Grated Coconut & Mustard",
      "Hing (Asafoetida) & Red Chilli"
    ],
    "keywords": [
      "chana",
      "channa",
      "sundal",
      "peas",
      "moong",
      "pachai",
      "kadalai",
      "groundnut",
      "coconut",
      "mustard",
      "chilli",
      "pooja",
      "agarbatti",
      "camphor"
    ],
    "dates": {
      "2025": {
        "date": "2025-09-22",
        "start": "2025-09-21",
        "end": "2025-09-30",
        "cutoff": null
      },
      "2026": {
        "date": "2026-10-11",
        "start": "2026-10-10",
        "end": "2026-10-19",
        "cutoff": "2026-10-05"
      },
      "2027": {
        "date": "2027-10-01",
        "start": "2027-09-30",
        "end": "2027-10-09",
        "cutoff": "2027-09-25"
      },
      "2028": {
        "date": "2028-09-20",
        "start": "2028-09-19",
        "end": "2028-09-28",
        "cutoff": "2028-09-14"
      }
    }
  },
  {
    "id": "ayudha_pooja",
    "name": "Ayudha Pooja & Saraswathi Pooja",
    "tamilName": "ஆயுத பூஜை & சரஸ்வதி பூஜை",
    "shortLabel": "Ayudha Pooja",
    "icon": "🛠️",
    "gradient": "from-amber-800 via-orange-700 to-rose-700",
    "tier": "Peak (Single Day Highest FMCG)",
    "rule": "Purattasi Mahanavami (Shifts Sep–Oct)",
    "surgePercent": "+90%",
    "description": "The highest single-day retail FMCG transaction volume in Tamil Nadu. Every vehicle, machine, shop, and home buys Pori (puffed rice), Pottukadalai (roasted gram), Country Jaggery, Sweets candy drops, Bananas, Lemons, Agarbatti, and Lamp oils.",
    "stockingAdvice": "Pre-order 4x usual volume of Pori and Roasted Gram directly from mills by Oct 14 to avoid stockouts.",
    "keyCategories": [
      "Pori (Puffed Rice 500g Bags)",
      "Roasted Gram (Pottukadalai 500g)",
      "Country Jaggery / Nattu Sakkarai",
      "Pooja Oils (Dheepam & Porna)",
      "Lemons & Fruits"
    ],
    "keywords": [
      "pori",
      "pottukadalai",
      "vellam",
      "jaggery",
      "groundnut",
      "lemon",
      "camphor",
      "agarbatti",
      "sambrani",
      "deepam",
      "pooja",
      "sweets",
      "notebook",
      "pen"
    ],
    "dates": {
      "2025": {
        "date": "2025-10-01",
        "start": "2025-09-27",
        "end": "2025-10-02",
        "cutoff": null
      },
      "2026": {
        "date": "2026-10-19",
        "start": "2026-10-16",
        "end": "2026-10-20",
        "cutoff": "2026-10-14"
      },
      "2027": {
        "date": "2027-10-09",
        "start": "2027-10-06",
        "end": "2027-10-10",
        "cutoff": "2027-10-03"
      },
      "2028": {
        "date": "2028-09-28",
        "start": "2028-09-25",
        "end": "2028-09-29",
        "cutoff": "2028-09-22"
      }
    }
  },
  {
    "id": "deepavali",
    "name": "Deepavali (Diwali Mega Shopping Week)",
    "tamilName": "தீபாவளி பெருந்திருவிழா & பலகார சீசன்",
    "shortLabel": "Deepavali",
    "icon": "✨",
    "gradient": "from-purple-900 via-rose-800 to-amber-700",
    "tier": "Peak (Year Highest Turnover)",
    "rule": "Aipasi Amavasya / Naraka Chaturdashi (Lunisolar shifts Oct–Nov)",
    "surgePercent": "+135%",
    "description": "The absolute apex of the retail grocery year. Families bake multiple kilos of sweets and savouries. Astounding demand for Cooking oils (1L & 5L cans), Pure Ghee, Maida, Rava, Sugar, Gram flour (Besan), Cashews, Almonds, and Crackers snack hampers.",
    "stockingAdvice": "Book bulk 5L Sunflower Oil cans and Ghee inventory 10 days in advance. Package ready-to-buy \"Diwali Sweet Maker Combos\".",
    "keyCategories": [
      "Refined Cooking Oils (1L & 5L)",
      "Pure Ghee Jars (200ml, 500ml, 1L)",
      "Sugar & Sweeteners (1kg & 5kg)",
      "Maida, Rava & Besan Flours",
      "Dry Fruits, Sweets & Crackers Hampers"
    ],
    "keywords": [
      "ghee",
      "oil",
      "sunflower",
      "gingelly",
      "maida",
      "besan",
      "rava",
      "sugar",
      "vellam",
      "cashew",
      "badam",
      "raisin",
      "gulab jamun",
      "chocolate",
      "sweets",
      "halwa",
      "soan papdi"
    ],
    "dates": {
      "2025": {
        "date": "2025-10-20",
        "start": "2025-10-15",
        "end": "2025-10-20",
        "cutoff": null
      },
      "2026": {
        "date": "2026-11-08",
        "start": "2026-11-03",
        "end": "2026-11-08",
        "cutoff": "2026-10-28"
      },
      "2027": {
        "date": "2027-10-29",
        "start": "2027-10-24",
        "end": "2027-10-29",
        "cutoff": "2027-10-19"
      },
      "2028": {
        "date": "2028-10-17",
        "start": "2028-10-12",
        "end": "2028-10-17",
        "cutoff": "2028-10-08"
      }
    }
  },
  {
    "id": "karthigai_deepam",
    "name": "Karthigai Deepam (Festival of 1,000 Lamps)",
    "tamilName": "திருக்கார்த்திகை தீபத் திருவிழா",
    "shortLabel": "Karthigai",
    "icon": "🪔",
    "gradient": "from-amber-800 via-orange-700 to-red-800",
    "tier": "High",
    "rule": "Karthigai Pournami Krittika Nakshatra (Late Nov - Early Dec)",
    "surgePercent": "+50%",
    "description": "Lighting oil and jaggery pori festival. Surges in Dheepam Lamp Oil, Idhayam Gingelly/Sesame Oil, Clay Agal Vilakku wicks, Pori, and Jaggery for Pori Urundai.",
    "stockingAdvice": "Create center stack for Dheepam Lamp Oil and cotton wicks. Offer discount on 1L Gingelly oil.",
    "keyCategories": [
      "Gingelly / Sesame Oil (Idhayam)",
      "Dheepam Lamp Oil & Wicks",
      "Clay Lamps & Diyas",
      "Jaggery & Pori for Urundai"
    ],
    "keywords": [
      "deepam",
      "dheepam",
      "lamp",
      "oil",
      "gingelly",
      "sesame",
      "idhayam",
      "ghee",
      "batter",
      "idli",
      "dosa",
      "sugar",
      "vellam",
      "jaggery",
      "pori",
      "aval",
      "vilakku",
      "agal",
      "wicks",
      "thiri",
      "camphor",
      "karpooram",
      "match",
      "agarbatti",
      "pooja"
    ],
    "dates": {
      "2025": {
        "date": "2025-12-04",
        "start": "2025-12-02",
        "end": "2025-12-05",
        "cutoff": null
      },
      "2026": {
        "date": "2026-11-24",
        "start": "2026-11-22",
        "end": "2026-11-25",
        "cutoff": "2026-11-18"
      },
      "2027": {
        "date": "2027-12-13",
        "start": "2027-12-11",
        "end": "2027-12-14",
        "cutoff": "2027-12-07"
      },
      "2028": {
        "date": "2028-12-01",
        "start": "2028-11-29",
        "end": "2028-12-02",
        "cutoff": "2028-11-25"
      }
    }
  },
  {
    "id": "margazhi_temple_month",
    "name": "Margazhi Devotional Month Begins",
    "tamilName": "மார்கழி மாத திருப்பாவை பக்தி மாதம்",
    "shortLabel": "Margazhi",
    "icon": "🛕",
    "gradient": "from-indigo-900 via-amber-800 to-orange-800",
    "tier": "High",
    "rule": "Margazhi 1 (Solar ingress - Dec 16)",
    "surgePercent": "+45%",
    "description": "30 days of pre-dawn temple visits and Tiruppavai recitation. Constant daily demand for Ven Pongal ingredients: Raw rice, Split Moong dal, Whole Black Pepper (Milagu), Cumin seeds (Jeeragam), Pure Ghee, and Cashews.",
    "stockingAdvice": "Display \"Margazhi Ven Pongal Combo\" in 1kg kits.",
    "keyCategories": [
      "Pacharisi Raw Rice",
      "Split Moong Dal (Paasi Paruppu)",
      "Black Pepper & Cumin Seeds",
      "Pure Cow Ghee",
      "Dheepam Oil & Camphor"
    ],
    "keywords": [
      "pacharisi",
      "raw rice",
      "ponni",
      "moong",
      "paasi",
      "paruppu",
      "pepper",
      "milagu",
      "cumin",
      "jeera",
      "seeragam",
      "ghee",
      "cashew",
      "deepam",
      "dheepam",
      "oil",
      "camphor",
      "karpooram",
      "agarbatti",
      "pooja",
      "vellam"
    ],
    "dates": {
      "2025": {
        "date": "2025-12-16",
        "start": "2025-12-15",
        "end": "2025-12-20",
        "cutoff": null
      },
      "2026": {
        "date": "2026-12-16",
        "start": "2026-12-15",
        "end": "2026-12-20",
        "cutoff": "2026-12-10"
      },
      "2027": {
        "date": "2027-12-16",
        "start": "2027-12-15",
        "end": "2027-12-20",
        "cutoff": "2027-12-10"
      },
      "2028": {
        "date": "2028-12-16",
        "start": "2028-12-15",
        "end": "2028-12-20",
        "cutoff": "2028-12-10"
      }
    }
  },
  {
    "id": "christmas_newyear",
    "name": "Christmas Eve & Christmas Grand Day",
    "tamilName": "கிறிஸ்துமஸ் பெருநாள் விருந்து",
    "shortLabel": "Christmas",
    "icon": "🎄",
    "gradient": "from-red-800 via-emerald-800 to-rose-900",
    "tier": "Very High",
    "rule": "Gregorian Fixed (December 24–25)",
    "surgePercent": "+65%",
    "description": "Baking and family feasts. High demand for Plum Cakes, Cocoa powder, Baking powder, Vanilla essence, Tutti frutti, Cashews, Raisins, Farm eggs, Butter, Chocolates, and soft drinks.",
    "stockingAdvice": "Ensure beverage refrigeration is fully stocked. Set up front-of-store Christmas Cake and gift hamper display.",
    "keyCategories": [
      "Plum Cakes & Bakery",
      "Butter & Cream",
      "Soft Drinks & Juices",
      "Chocolates & Gifts",
      "Baking Essentials & Dry Fruits"
    ],
    "keywords": [
      "cake",
      "plum cake",
      "butter",
      "cream",
      "maida",
      "sugar",
      "chocolate",
      "dairy milk",
      "kitkat",
      "ferrero",
      "cashew",
      "raisin",
      "badam",
      "soft drink",
      "coke",
      "pepsi",
      "sprite",
      "juice",
      "biscuit",
      "egg",
      "ice cream"
    ],
    "dates": {
      "2025": {
        "date": "2025-12-25",
        "start": "2025-12-23",
        "end": "2025-12-26",
        "cutoff": null
      },
      "2026": {
        "date": "2026-12-25",
        "start": "2026-12-23",
        "end": "2026-12-26",
        "cutoff": "2026-12-18"
      },
      "2027": {
        "date": "2027-12-25",
        "start": "2027-12-23",
        "end": "2027-12-26",
        "cutoff": "2027-12-18"
      },
      "2028": {
        "date": "2028-12-25",
        "start": "2028-12-23",
        "end": "2028-12-26",
        "cutoff": "2028-12-18"
      }
    }
  }
];

  function toYmdLocal(d) {
    const dt = (d instanceof Date) ? d : new Date(d || Date.now());
    const y = dt.getFullYear();
    const m = String(dt.getMonth() + 1).padStart(2, '0');
    const day = String(dt.getDate()).padStart(2, '0');
    return y + '-' + m + '-' + day;
  }

  function parseYmdUtcMs(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return 0;
    return Date.UTC(parts[0], parts[1] - 1, parts[2]);
  }

  function formatDisplayDate(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return ymd;
    const dt = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
    return dt.toLocaleDateString('en-IN', {
      weekday: 'long',
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      timeZone: 'UTC'
    });
  }

  function formatShortDate(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return ymd;
    const dt = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
    return dt.toLocaleDateString('en-IN', {
      month: 'short',
      day: 'numeric',
      timeZone: 'UTC'
    });
  }

  function getDateSpecForYear(fest, yearNum) {
    const yrStr = String(yearNum);
    if (fest.dates && fest.dates[yrStr]) {
      return fest.dates[yrStr];
    }
    // Extrapolate gracefully beyond 2028 by mapping 2028 dates onto target year
    const base = fest.dates && (fest.dates['2028'] || fest.dates['2026']);
    if (!base) return null;
    const replaceYear = (s) => yrStr + s.slice(4);
    return {
      date: replaceYear(base.date),
      start: replaceYear(base.start),
      end: replaceYear(base.end),
      cutoff: base.cutoff ? replaceYear(base.cutoff) : null
    };
  }

  function resolvePreviewDate(dateInput) {
    if (dateInput) return toYmdLocal(dateInput);
    if (typeof window !== 'undefined' && window.location && window.location.search) {
      try {
        const qp = new URLSearchParams(window.location.search).get('festivalDate');
        if (qp && /^\d{4}-\d{2}-\d{2}$/.test(qp)) return qp;
      } catch (e) {}
    }
    return toYmdLocal(new Date());
  }

  function buildTimeline(centerYear) {
    const events = [];
    for (const yr of [centerYear - 1, centerYear, centerYear + 1]) {
      for (const f of RANI_FESTIVAL_SEQUENCE) {
        const spec = getDateSpecForYear(f, yr);
        if (!spec) continue;
        events.push({
          festival: f,
          year: yr,
          date: spec.date,
          start: spec.start,
          end: spec.end,
          cutoff: spec.cutoff
        });
      }
    }
    events.sort((a, b) => a.date.localeCompare(b.date));
    return events;
  }

  function getActiveFestival(dateInput) {
    const todayStr = resolvePreviewDate(dateInput);
    const todayMs = parseYmdUtcMs(todayStr);
    const yearNum = Number(todayStr.slice(0, 4)) || new Date().getFullYear();
    const timeline = buildTimeline(yearNum);

    // Pick first festival whose celebration window has not finished yet (end >= today)
    // Prefer currently LIVE festival if multiple windows overlap, otherwise nearest upcoming
    const nonExpired = timeline.filter(ev => ev.end >= todayStr);
    const liveMatches = nonExpired.filter(ev => todayStr >= ev.start && todayStr <= ev.end);
    const chosen = liveMatches.length > 0 ? liveMatches[0] : (nonExpired[0] || timeline[timeline.length - 1]);

    const chosenIdx = timeline.indexOf(chosen);
    const upcomingSequence = timeline.slice(chosenIdx, chosenIdx + 4).map(ev => {
      const diffDays = Math.round((parseYmdUtcMs(ev.date) - todayMs) / 86400000);
      return {
        ...ev.festival,
        date: ev.date,
        start: ev.start,
        end: ev.end,
        shortDate: formatShortDate(ev.date),
        formattedDate: formatDisplayDate(ev.date),
        isLive: todayStr >= ev.start && todayStr <= ev.end,
        daysUntil: diffDays
      };
    });

    const active = upcomingSequence[0];
    const nextUp = upcomingSequence[1] || active;
    let countdownText = '';
    if (active.daysUntil === 0) countdownText = 'Celebration Today!';
    else if (active.isLive && active.daysUntil > 0) countdownText = 'Live Now • Main Day in ' + active.daysUntil + 'd';
    else if (active.isLive) countdownText = 'Live Festival Week';
    else if (active.daysUntil === 1) countdownText = 'Tomorrow!';
    else countdownText = 'In ' + active.daysUntil + ' Days';

    return {
      todayStr,
      active,
      nextUp,
      countdownText,
      upcomingSequence,
      allFestivals: RANI_FESTIVAL_SEQUENCE
    };
  }

  const api = {
    RANI_FESTIVAL_SEQUENCE,
    getActiveFestival,
    formatDisplayDate,
    formatShortDate
  };

  if (typeof window !== 'undefined') {
    window.RaniFestivalEngine = api;
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
