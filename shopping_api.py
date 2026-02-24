import requests

API_KEY = "6589fbe87883e436705281f134f7bc371dd2bb9055f18117a8ea0faeac397999"

def search_product(product_name):
    url = "https://serpapi.com/search"

    params = {
        "engine": "google_shopping",
        "q": product_name,
        "api_key": API_KEY,
        "gl": "in",
        "hl": "en"
    }

    response = requests.get(url, params=params)
    data = response.json()

    results = []

    if "shopping_results" in data:
        for item in data["shopping_results"][:10]:
            title = item.get("title", "")
            price = item.get("price", "0").replace("₹", "").replace(",", "")
            source = item.get("source", "")
            link = item.get("link", "")
            rating = item.get("rating", "N/A")

            try:
                price = float(price)
            except:
                continue

            results.append({
                "title": title,
                "website": source,
                "price": price,
                "rating": rating,
                "link": link
            })

    return results