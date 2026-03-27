from duckduckgo_search import DDGS
import json

topic = "Bhopal gas tragedy"
print(f"📡 Testing DDG Image Search for: {topic}")

try:
    with DDGS() as ddgs:
        results = list(ddgs.images(topic, max_results=10))
        print(f"✅ Found {len(results)} images.")
        for i, r in enumerate(results):
            print(f"{i+1}. {r['image']}")
except Exception as e:
    print(f"❌ Error: {e}")
