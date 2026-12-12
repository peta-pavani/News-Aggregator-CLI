import requests
import json

API_KEY = "5894bfd775f24f9c855cd53d0b91d6bc"

URL = "https://newsapi.org/v2/top-headlines"


def fetch_news(country="us"):

    params = {
        "country": country,
        "apiKey": API_KEY
    }

    response = requests.get(URL, params=params)

    data = response.json()
    print(data)

    if "articles" not in data:
        print("API Error:", data)
    return []

    news = []

    for article in data["articles"]:

        news.append({
            "title": article["title"],
            "source": article["source"]["name"],
            "publishedAt": article["publishedAt"],
            "url": article["url"]
        })

    with open("news.json","w") as f:
        json.dump(news,f,indent=4)

    return news