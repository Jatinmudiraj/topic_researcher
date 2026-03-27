from app.services.media_service import media_service
from app.services.wiki_media_service import WikiMediaService
import json

topic = "Bhopal gas tragedy"
print(f"📡 Testing MediaService.download_images for: {topic}")

# Mock extra urls
extra_urls = []

media_service.download_images(topic, limit=10, extra_urls=extra_urls)
