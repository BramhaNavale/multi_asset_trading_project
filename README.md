
📊 Multi-Asset Trading & Market Analytics Dashboard

*(Excel + Python)*

## 🔍 Project Overview

This project is a **multi-asset market analysis toolkit** designed to replicate the **daily workflow of a Sales & Trading analyst**.
It integrates **Python for data processing and automation** with **Excel for trader-style analysis and visualization**.

The focus is on **market intuition, cross-asset relationships, and risk interpretation**, not predictive modeling.

---

## 🎯 Objectives

* Track and analyze **Equities, Rates, FX, and Commodities**
* Build a **professional Excel dashboard** similar to a trading desk workbook
* Automate data collection and updates using Python
* Translate market data into **clear, actionable insights**

---

## 🧱 Asset Coverage

### Equities

* S&P 500
* NIFTY 50
* NASDAQ 100

### Fixed Income (Rates)

* US 2Y Treasury Yield
* US 10Y Treasury Yield

### FX

* USD/INR
* EUR/USD

### Commodities

* Gold
* Crude Oil (WTI)

---

## 🛠️ Tech Stack

**Python**

* pandas, numpy
* yfinance (market data)
* FRED API (US Treasury yields)
* openpyxl (Excel automation)

**Excel**

* Formula-driven analytics
* Trader-style tables and charts
* Conditional formatting & heatmaps

---

## 📁 Project Structure

```
multi_asset_trading_project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── excel/
│   └── market_dashboard.xlsx
│
├── python/
│   ├── data_fetch.py
│   ├── market_metrics.py
│   ├── export_to_excel.py
│
├── insights/
│   └── market_notes.md
│
├── .env
├── .gitignore
└── README.md
```

---

## 📊 Dashboard Components (Excel)

### 1️⃣ Market Overview

* Latest asset levels
* Equity returns (%)
* Yield changes (bps) for rates
* 30-day volatility
* Key charts:

  * Equity performance (indexed)
  * US 10Y yield vs equity index

### 2️⃣ Returns & Volatility

* Average daily return
* Annualized return
* Annualized volatility
* **Risk–Return scatter plot** (core desk visualization)

### 3️⃣ Correlation Analysis

* Cross-asset correlation matrix
* Heatmap highlighting risk-on / risk-off relationships

### 4️⃣ Drawdowns

* Running peak analysis
* Max drawdown for major equity indices
* Drawdown time-series chart (pain analysis)

### 5️⃣ Bond Sensitivity

* Duration-based price impact
* +100 bps rate shock analysis
* Clear rate risk intuition (no over-engineering)

### 6️⃣ Market View

* Qualitative trader-style market commentary
* Cross-asset interpretation (Equities, Rates, FX, Commodities)
* Regime identification (risk-on / risk-off)

---

## 🐍 Python Workflow

1. **Data Fetching**

   * Pulls multi-asset data from Yahoo Finance & FRED
   * Aligns dates and cleans series

2. **Analytics Engine**

   * Computes returns, volatility, correlations
   * Prepares structured outputs

3. **Excel Export**

   * Automatically updates the `Data_Log` sheet
   * One-click refresh for the entire dashboard

---

## 🧠 Key Insights & Learning Outcomes

* Practical understanding of **cross-asset dynamics**
* Difference between **market movement** and **risk impact**
* How rates influence equities and FX
* Importance of drawdowns vs volatility
* Desk-style presentation and communication of market data

---

## 💼 Why This Project Matters

This project mirrors how **Sales & Trading desks actually work**:

* Python is used for **data reliability and automation**
* Excel is used for **interpretation and decision support**
* Focus is on **market behavior**, not academic modeling

It demonstrates:

* Market intuition
* Risk awareness
* Strong Excel + Python integration
* Professional presentation

---

## 🚀 Future Enhancements (Optional)

* Rolling correlation analysis
* Scenario stress testing
* Streamlit front-end for live dashboards
* Intraday data integration

---

## 👤 Author

**Bramha Navale**
Engineering Student (AI & Data Science)
Interested in **Sales & Trading, FICC, and Market Analytics**

