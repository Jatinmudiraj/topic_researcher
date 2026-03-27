from app.services.bing_media_service import BingMediaService
import json

bing = BingMediaService()
topics = ["Bhopal gas tragedy", "Indira Gandhi assassination"]
for topic in topics:
    print(f"\n📡 Testing Bing Media for: {topic}")
    urls = bing.get_bing_images(topic, limit=10)
    print(f"✅ Found {len(urls)} images.")
    for i, url in enumerate(urls[:5]):
        print(f"{i+1}. {url}")
