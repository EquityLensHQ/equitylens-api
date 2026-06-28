"""
Take ETF metadata -> compute 12-month returns -> return structured market view

12M Return = (last close - close 12 months ago) / close 12 months ago * 100

Presentation of data for Market Overview 
"""

import pandas as pd
from datetime import datetime, timedelta

from app.cache.redis_client import get_cache, set_cache
from app.services.market_data import get_stock_data_12m, get_market_overview_data
from app.data.etf_metadata import ETF_METADATA


def calculate_12m_return(df: pd.DataFrame):
    """
    Expects df with columns: date, close
    """

    if df is None or len(df) < 2:
        return None

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    latest_price = df["close"].iloc[-1]

    # approx 252 trading days ~ 12 months
    if len(df) < 252:
        past_price = df["close"].iloc[0]
    else:
        past_price = df["close"].iloc[-252]

    if past_price == 0:
        return None

    return round(((latest_price - past_price) / past_price) * 100, 2)



def build_overview(db):

    cache_key = "market_overview"

    cached = get_cache(cache_key)
    if cached:
        print("Redis hit: market overview")
        return cached

    grouped = {}

    tickers = [
        etf["ticker"]
        for etf in ETF_METADATA
    ]

    print(f"Fetching batch data for {len(tickers)} tickers:")
    print(tickers)


    try:

        rows = get_market_overview_data(
            db,
            tickers
        )

        print(f"Database returned {len(rows)} rows")


        stocks_by_ticker = {}

        for row in rows:

            if row.ticker not in stocks_by_ticker:
                stocks_by_ticker[row.ticker] = []

            stocks_by_ticker[row.ticker].append({
                "date": row.date,
                "close": row.close
            })


        print(
            f"Grouped data for {len(stocks_by_ticker)} tickers"
        )


        for etf in ETF_METADATA:

            ticker = etf["ticker"]

            print(f"Processing {ticker}")


            stock_data = stocks_by_ticker.get(
                ticker,
                []
            )

            df = pd.DataFrame(stock_data)

            return_12m = calculate_12m_return(df)


            enriched = {
                "ticker": ticker,
                "name": etf["name"],
                "return_12m": return_12m
            }


            category = etf["category"]

            if category not in grouped:
                grouped[category] = []


            grouped[category].append(enriched)


    except Exception as e:
        print(f"Overview error: {e}")


    set_cache(cache_key, grouped)
    print("Redis saved: market overview")


    return grouped