import requests

search_term = "hilarious"
rating = "g"
api_key = "hpvZycW22qCjn5cRM1xtWB8NKq4dQ2My"
limit = 10

url = (
    f"https://api.giphy.com/v1/gifs/search"
    f"?q={search_term}&rating={rating}"
    f"&api_key={api_key}&limit={limit}"
)

response = requests.get(url)

if response.status_code == 200:
    gifs = response.json()

    print("Total GIFs received:", len(gifs["data"]))

    tall_gifs = [
        gif for gif in gifs["data"]
        if int(gif["images"]["original"]["height"]) > 100
    ]

    print("\nGIFs with height greater than 100:")
    print("Number of GIFs:", len(tall_gifs))

    for gif in tall_gifs:
        print(gif["url"])

else:
    print("Error:", response.status_code)
