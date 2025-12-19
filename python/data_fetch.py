import os
from dotenv import load_dotenv

# Force load .env from project root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

from fredapi import Fred
import pandas as pd
import yfinance as yf

# -----------------------------
# Configuration
# -----------------------------
START_DATE = "2022-01-01"
END_DATE = None  # None = today

FRED_API_KEY = os.getenv("FRED_API_KEY")
fred = Fred(api_key=FRED_API_KEY)

# -----------------------------
# Asset Tickers
# -----------------------------
yahoo_tickers = {
    "SP500": "^GSPC",
    "NIFTY": "^NSEI",
    "NASDAQ": "^NDX",
    "USDINR": "USDINR=X",
    "EURUSD": "EURUSD=X",
    "GOLD": "GC=F",
    "OIL": "CL=F"
}

fred_series = {
    "US2Y": "DGS2",
    "US10Y": "DGS10"
}

# -----------------------------
# Fetch Yahoo Finance Data
# -----------------------------
price_data = yf.download(
    list(yahoo_tickers.values()),
    start=START_DATE,
    end=END_DATE,
    auto_adjust=False
)["Adj Close"]


price_data.columns = yahoo_tickers.keys()

# -----------------------------
# Fetch FRED Yield Data
# -----------------------------
yield_data = pd.DataFrame()

for name, series in fred_series.items():
    yield_data[name] = fred.get_series(series, START_DATE)

# -----------------------------
# Combine & Clean
# -----------------------------
data = pd.concat([price_data, yield_data], axis=1)
data.index.name = "Date"
data = data.dropna()

print("Data fetched successfully")
print(data.tail())
