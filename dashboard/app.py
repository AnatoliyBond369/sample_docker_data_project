import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import os

DB_URL = (
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

engine = create_engine(DB_URL)

st.title("Crypto Price Dashboard")

coins = pd.read_sql("SELECT symbol FROM coins", engine)

if coins.empty:
    st.warning("No data available yet.")
    st.stop()

selected_coin = st.selectbox("Select Coin", coins["symbol"])

query = f"""
SELECT price, collected_at
FROM prices
JOIN coins ON prices.coin_id = coins.id
WHERE coins.symbol = '{selected_coin}'
ORDER BY collected_at DESC
LIMIT 200
"""

df = pd.read_sql(query, engine)

df = df.sort_values("collected_at")

st.line_chart(df.set_index("collected_at")["price"])

st.metric("Latest Price", f"${df['price'].iloc[-1]:,.2f}")

volatility = df["price"].std()
st.metric("Volatility (std)", f"{volatility:.4f}")

st.dataframe(df.tail(20))
