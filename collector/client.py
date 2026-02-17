import requests
from tenacity import retry, stop_after_attempt, wait_fixed
from collector.config import API_URL, COINS_LIST

class CoinGeckoClient:

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def fetch_prices(self):
        params = {
            "ids": ",".join(COINS_LIST),
            "vs_currencies": "usd"
        }

        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        validated = {}
        for coin in COINS_LIST:
            if coin in data and "usd" in data[coin]:
                validated[coin] = float(data[coin]["usd"])

        return validated
