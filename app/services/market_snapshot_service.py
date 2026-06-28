"""
reusable analytics engine, contains RSI for list of ETFs.
"""

import pandas as pd
from datetime import date, timedelta

from app.data.etf_metadata import ETF_METADATA
from app.repositories.stock_repository import get_stocks_by_range
from app.indicators.rsi import calculate_rsi_wilder
from app.services.overview_service import calculate_12m_return



def build_market_snapshot(db):

    tickers = [
        etf["ticker"]
        for etf in ETF_METADATA
    ]


    end_date = date.today()
    start_date = end_date - timedelta(days=365)


    rows = get_stocks_by_range(
        db,
        tickers,
        start_date,
        end_date
    )


    data_by_ticker = {}


    for row in rows:

        if row.ticker not in data_by_ticker:
            data_by_ticker[row.ticker] = []


        data_by_ticker[row.ticker].append({
            "date": row.date,
            "close": row.close
        })


    snapshot = []


    for etf in ETF_METADATA:

        ticker = etf["ticker"]


        df = pd.DataFrame(
            data_by_ticker.get(ticker, [])
        )

        df = df.sort_values("date")

        



        if df.empty:
            continue
        
        
        return_12m = calculate_12m_return(df)

        if pd.isna(return_12m):
            return_12m = None

        df["close"] = df["close"].round(2)
        recent_close = df["close"].tail(16)
        print("Recent close")
        print(recent_close)
        rsi_series = calculate_rsi_wilder(recent_close)

        rsi = rsi_series.iloc[-1]
        #print("iloc")
        #print(rsi)

        if pd.isna(rsi):
            rsi = None


        snapshot.append({
            "ticker": ticker,
            "name": etf["name"],
            "category": etf["category"],
            "return_12m": return_12m,
            "rsi": rsi
        })

    
    # filter out bad RSI values (important)
    clean_snapshot = [
        x for x in snapshot
        if x["rsi"] is not None
    ]

    sorted_by_rsi = sorted(
        clean_snapshot,
        key=lambda x: x["rsi"]
    )

    bottom_5_rsi = sorted_by_rsi[:5]
    top_5_rsi = sorted_by_rsi[-5:]
    
    return {
        "items": snapshot,
        "top_rsi": list(reversed(top_5_rsi)),
        "bottom_rsi": bottom_5_rsi
    }