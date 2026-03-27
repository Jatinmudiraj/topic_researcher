from googlesearch import search
try:
    for url in search("Chernobyl disaster news analysis", num_results=5):
        print(f"Found: {url}")
except Exception as e:
    print(f"Error: {e}")
