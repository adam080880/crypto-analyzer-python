import cred
import pandas as pd
import matplotlib.pyplot as plt
from binance.client import Client

client = cred.init()

klines = client.get_klines(symbol="BTCUSDT", interval=Client.KLINE_INTERVAL_1DAY, limit=1000)

df = pd.DataFrame(klines, columns=[
    "timestamp", "open", "high", "low", "close", "volume",
    "close_time", "quote_asset_volume", "num_trades",
    "taker_buy_base", "taker_buy_quote", "ignore"
])

df["close"] = df["close"].astype(float)

# --- Hitung MACD ---
short_ema = df["close"].ewm(span=12, adjust=False).mean()
long_ema = df["close"].ewm(span=26, adjust=False).mean()

df["MACD"] = short_ema - long_ema
df["Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()

# --- Deteksi sinyal buy/sell ---
df["Position"] = 0
df["Position"] = df["MACD"] > df["Signal"]
df["Signal"] = df["Position"].diff()  # +1 = buy, -1 = sell

# --- Simulasi trade ---
trades = []
entry_price = None
for i, row in df.iterrows():
    if row["Signal"] == True:  # BUY
        entry_price = row["close"]
    elif row["Signal"] == False and entry_price is not None:  # SELL
        exit_price = row["close"]
        profit = exit_price - entry_price
        trades.append(profit)
        entry_price = None

# --- Hitung winrate ---
wins = sum([1 for t in trades if t > 0])
losses = sum([1 for t in trades if t <= 0])
winrate = wins / len(trades) * 100 if trades else 0

print(f"Total trades: {len(trades)}")
print(f"Wins: {wins}, Losses: {losses}")
print(f"Winrate: {winrate:.2f}%")


