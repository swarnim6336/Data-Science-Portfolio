import pandas as pd
import sys

try:
    df = pd.read_excel('leads_temp.xlsx')
    print(f"File: WADesk Leads Results.xlsx")
    print(f"Total Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\n### Data Info:\n")
    df.info()
    print("\n### First 5 Rows Sample:\n")
    print(df.head(5).to_string())
except Exception as e:
    print(f"Error reading file: {e}")
