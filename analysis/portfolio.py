import yfinance as yf
import pandas as pd
import numpy as np
tickers = ["AAPL", "GOOGL", "MSFT", "META", "PLTR", "NVDA"]

data = yf.download(tickers, start = "2024-1-1", end= "2025-1-1")
price = data["Close"]
returns = price.pct_change()
avg_daily = returns.mean()
volatility = returns.std()
a_dreturn = avg_daily*252
a_dvolatiitiy = volatility*np.sqrt(252)
print("Annualized daily return\n", a_dreturn)
print("Annualized volatility\n", a_dvolatiitiy)