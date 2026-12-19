# Live Cryptocurrency Price Tracker using CoinGecko
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

def main():
    url = (
        "https://api.coingecko.com/api/v3/coins/markets"
        "?vs_currency=usd&ids=bitcoin,ethereum,dogecoin"
        "&price_change_percentage=24h"
    )
    request = Request(url, headers={"User-Agent": "SkillNexis-Week4-Student-Project"})

    try:
        with urlopen(request, timeout=20) as response:
            coins = json.loads(response.read().decode("utf-8"))

        print("\n--- CRYPTOCURRENCY PRICES (USD) ---")
        for coin in coins:
            print(f"\n{coin['name']} ({coin['symbol'].upper()})")
            print("Current price: $", coin.get("current_price"))
            print("24-hour change:", coin.get("price_change_percentage_24h"), "%")
    except HTTPError as error:
        print("API request failed:", error.code, "- Try again later.")
    except URLError:
        print("Network error. Check your internet connection.")

if __name__ == "__main__":
    main()
