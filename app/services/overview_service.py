"""
Take ETF metadata -> compute 12-month returns -> return structured market view

12M Return = (last close - close 12 months ago) / close 12 months ago * 100

"""

import pandas as pd
from datetime import datetime, timedelta

from app.services.market_data import get_stock_data_12m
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
    """
    Main function that builds full market overview
    """

    grouped = {}

    for etf in ETF_METADATA:

        ticker = etf["ticker"]

        try:
            response = get_stock_data_12m(db, ticker)

            df = pd.DataFrame(response["data"])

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
            print(f"Error processing {ticker}: {e}")

    return grouped