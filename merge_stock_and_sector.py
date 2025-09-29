import plotly.express as px
import pandas as pd

# Stock Data origin
# Licensed CC0: public domain
# https://www.kaggle.com/datasets/szrlee/stock-time-series-20050101-to-20171231

# load DataFrame: all_stocks_2006-01-01_to_2018-01-01.csv
df_stocks = pd.read_csv('../data/all_stocks_2006-01-01_to_2018-01-01.csv',comment='#')
df_stocks['Date'] = pd.to_datetime(df_stocks['Date'])
df_stocks['year'] = df_stocks['Date'].dt.year

# load DataFrame sector/company data
df_sectors = pd.read_csv('../data/stock_sector_company.csv',comment='#')

# create new DataFrame: merge stock data with sector/company data based on matching 'Name' to 'stock'
# like a SQL left join - all records from df_stocks are kept and matching records from df_sectors are added
df_merged = pd.merge(df_stocks, df_sectors, left_on='Name', right_on='stock', how='left')

# Write to CSV, excluding the index
df_merged.to_csv("../data/stock_sector_merge.csv", index=False, encoding="utf-8")
