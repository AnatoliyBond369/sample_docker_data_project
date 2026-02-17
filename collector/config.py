import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASS"),
}

COINS_LIST = os.getenv("COINS_LIST", "bitcoin").split(",")
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL", 60))

API_URL = "https://api.coingecko.com/api/v3/simple/price"
