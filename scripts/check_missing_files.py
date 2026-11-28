import os

targets = [
    'favicon.ico',
    'public/favicon.ico',
    'manifest.json',
    'public/manifest.json',
    'landing.css',
    'public/landing.css',
    'SNS_Market_AI_Marketing_Partner_Presentation.pptx',
    'public/SNS_Market_AI_Marketing_Partner_Presentation.pptx',
    'google-merchant-feed.xml',
    'public/google-merchant-feed.xml',
    'images/rani_logo.png',
    'public/images/rani_logo.png'
]

for t in targets:
    print(f"{t}: exists={os.path.exists(t)}")
