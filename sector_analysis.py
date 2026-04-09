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

market = yf.download("^NSEI", start="2025-10-01", end="2026-04-01")["Close"]

market = market.dropna()

print(market.head())

market_returns = market.pct_change().dropna()

print(market_returns.head())

# Combine sector returns + market returns
combined = returns.copy()
combined["Market"] = market_returns

# Drop any mismatch rows
combined = combined.dropna()

print(combined.head())

import statsmodels.api as sm

# Choose one sector (start with Banking)
Y = combined["^NSEBANK"]
X = combined["Market"]

# Add constant (intercept)
X = sm.add_constant(X)

# Run regression
model = sm.OLS(Y, X).fit()

print(model.summary())

for sector in ["^CNXIT", "^CNXFMCG"]:
    Y = combined[sector]
    X = combined["Market"]
    
    X = sm.add_constant(X)
    
    model = sm.OLS(Y, X).fit()
    
    print("\n\n===== Regression for", sector, "=====")
    print(model.summary())