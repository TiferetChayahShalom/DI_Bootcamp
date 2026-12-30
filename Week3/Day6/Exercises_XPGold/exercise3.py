import requests

API_KEY = "hpvZycW22qCjn5cRM1xtWB8NKq4dQ2My"
BASE_URL = "https://api.giphy.com/v1/gifs/"


def get_gifs(endpoint, params=None):
    if params is None:
        params = {}

    params["api_key"] = API_KEY

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        return response.json()["data"]

    except requests.RequestException:
        return []


def main():
    search_term = input("What GIFs would you like to find? ").strip()

    if search_term:
        gifs = get_gifs(
            "search",
            {"q": search_term, "rating": "g", "limit": 10}
        )
    else:
        gifs = []

    if not gifs:
        print("We couldn't find your requested GIFs.")
        print("Showing today's trending GIFs instead.")

        gifs = get_gifs(
            "trending",
            {"rating": "g", "limit": 10}
        )

    if gifs:
        print("\nGIF results:")

        for gif in gifs:
            print(gif["url"])
    else:
        print("Unable to retrieve GIFs. Please try again later.")


if __name__ == "__main__":
    main()
