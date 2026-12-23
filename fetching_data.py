import yfinance as yf
import pandas as pd

# Downloading 5 years of data for reliance and goldbees
stock_raw = yf.download("RELIANCE.NS", start="2021-01-01", end="2026-01-01", interval="1d", auto_adjust=True)
gold_raw  = yf.download("GOLDBEES.NS", start="2021-01-01", end="2026-01-01", interval="1d", auto_adjust=True)

# 2. Downloading 10 years of daily NIFTY 50 index data
nifty_raw = yf.download("^NSEI", start="2016-01-01", end="2026-01-01", interval="1d", auto_adjust=False)

# 3. Cleaning them into simple tables with the exact columns 
stock = stock_raw[["Close"]].copy()
stock.columns = ["Adj_Price"]
stock["Ticker"] = "RELIANCE.NS"
stock.to_csv("stock.csv")

gold = gold_raw[["Close"]].copy()
gold.columns = ["Adj_Price"]
gold["Ticker"] = "GOLDBEES.NS"
gold.to_csv("gold.csv")

nifty = nifty_raw[["Close"]].copy()
nifty.columns = ["Close"]
nifty.to_csv("nifty50.csv")

print("Data fetched from Yahoo Finance and saved to stock.csv, gold.csv, and nifty50.csv")
