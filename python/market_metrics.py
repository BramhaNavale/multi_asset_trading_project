import pandas as pd
import os

from data_fetch import data

# -----------------------------
# Compute daily returns
# -----------------------------
returns = data.pct_change().dropna()

# -----------------------------
# Correlation matrix
# -----------------------------
correlation = returns.corr()

print("Correlation matrix created")
print(correlation)
