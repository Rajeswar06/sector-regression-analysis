import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

tickers = ["^NSEBANK", "^CNXIT", "^CNXFMCG"]

data = yf.download(tickers, start="2025-10-01", end="2026-04-01")

# Extract Adjusted Close safely
data = data["Close"]

data = data.dropna()

print(data.head())

returns = data.pct_change().dropna()

print(returns.head())

(data / data.iloc[0]).plot(figsize=(10,5))
plt.title("Sector Performance Comparison")
plt.xlabel("Date")
plt.ylabel("Normalized Price")
plt.show()

volatility = returns.rolling(window=7).std()

print(volatility)

volatility.plot(figsize=(10,5))
plt.title("Rolling Volatility (7-day)")
plt.xlabel("Date")
plt.ylabel("Volatility")
plt.show()

summary = pd.DataFrame({
    "Mean Return": returns.mean(),
    "Volatility": returns.std()
})

print(summary)