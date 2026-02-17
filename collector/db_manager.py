from sqlalchemy import create_engine, text
from datetime import datetime
from collector.config import DB_CONFIG

class DBManager:

    def __init__(self):
        db_url = (
            f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
            f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
        )
        self.engine = create_engine(db_url)

    def get_or_create_coin(self, symbol):
        with self.engine.begin() as conn:
            result = conn.execute(
                text("SELECT id FROM coins WHERE symbol = :symbol"),
                {"symbol": symbol}
            ).fetchone()

            if result:
                return result[0]

            result = conn.execute(
                text("INSERT INTO coins (symbol) VALUES (:symbol) RETURNING id"),
                {"symbol": symbol}
            ).fetchone()

            return result[0]

    def insert_price(self, symbol, price):
        coin_id = self.get_or_create_coin(symbol)

        with self.engine.begin() as conn:
            conn.execute(
                text("""
                    INSERT INTO prices (coin_id, price, collected_at)
                    VALUES (:coin_id, :price, :collected_at)
                """),
                {
                    "coin_id": coin_id,
                    "price": price,
                    "collected_at": datetime.utcnow()
                }
            )
