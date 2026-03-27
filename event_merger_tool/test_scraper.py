from app.services.fetch_parse_service import fetch_service, parse_service
import json

url = "https://en.wikipedia.org/wiki/Assassination_of_Indira_Gandhi"
print(f"📡 Testing Scraper for: {url}")

html = fetch_service.fetch_url(url)
if html:
    parsed = parse_service.parse_html(html, url)
    images = parsed.get('image_urls', [])
    print(f"✅ Found {len(images)} images.")
    for i, img in enumerate(images[:10]):
        print(f"{i+1}. {img}")
else:
    print("❌ Failed to fetch.")
