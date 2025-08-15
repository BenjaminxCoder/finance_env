import yfinance as yf
import matplotlib.pyplot as plt

ticker = "AAPL"
data = yf.download(ticker, start="2024-08-01", end="2025-08-01")
print(data.head())

plt.plot (data.index, data['Close'])
plt.title(f"{ticker} Closing Prices")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()