from app.services.wiki_media_service import WikiMediaService
import json

wiki = WikiMediaService()
topic = "Bhopal gas tragedy"
print(f"📡 Testing Wiki Media for: {topic}")

urls = wiki.get_wiki_images(topic, limit=10)
print(f"✅ Found {len(urls)} images.")
for i, url in enumerate(urls):
    print(f"{i+1}. {url}")
