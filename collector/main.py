import time
import logging
from collector.client import CoinGeckoClient
from collector.db_manager import DBManager
from collector.config import POLL_INTERVAL

logging.basicConfig(
    filename="logs/collector.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    client = CoinGeckoClient()
    db = DBManager()

    while True:
        try:
            prices = client.fetch_prices()

            for coin, price in prices.items():
                db.insert_price(coin, price)
                logging.info(f"Saved {coin}: {price}")

        except Exception as e:
            logging.error(f"Error occurred: {e}")

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
