import os
from binance.client import Client

# --- Ambil data historis dari Binance ---
def init():
    # load env
    client = Client(
        api_key=os.getenv("BINANCE_API_KEY"),
        api_secret=os.getenv("BINANCE_API_SECRET"),
    )

    return client

init()