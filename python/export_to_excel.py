import pandas as pd
from openpyxl import load_workbook
import os

from data_fetch import data  # reuse fetched data
import sys


# -----------------------------
# File Paths
# -----------------------------
EXCEL_PATH = os.path.join("excel", "market_dashboard.xlsx")
SHEET_NAME = "Data_Log"

# -----------------------------
# Export to Excel
# -----------------------------
with pd.ExcelWriter(
    EXCEL_PATH,
    engine="openpyxl",
    mode="a",
    if_sheet_exists="replace"
) as writer:
    data.to_excel(writer, sheet_name=SHEET_NAME)

print("Data successfully exported to Excel")

from market_metrics import correlation

with pd.ExcelWriter(
    EXCEL_PATH,
    engine="openpyxl",
    mode="a",
    if_sheet_exists="replace"
) as writer:
    correlation.to_excel(writer, sheet_name="Correlation")
print("Correlation matrix successfully exported to Excel")