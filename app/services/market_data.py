import json

import yfinance as yf
import pandas as pd

from app.cache.redis_client import get_cache, set_cache
from app.indicators.rsi import calculate_rsi #get calculate rsi method from indicators
from app.repositories.stock_repository import upsert_stock_prices, get_stock_by_range, get_date_bounds, get_stocks_by_range

from datetime import date, timedelta

# gets stock data directly from yfinance API
def fetch_stock_df(ticker: str, start_date, end_date):
    #download data from yfinance api
    df = yf.download(
        ticker,
        start=start_date,
        end=end_date
    )

    if df.empty:
        return df

    df.columns = df.columns.get_level_values(0)
    df = df.reset_index()

    return df


def fetch_and_store_stock(db, ticker: str, period: str = "5y"):
    df = fetch_stock_df(ticker, period) # fetch from yfinance

    if df.empty:
        return

    records = dataframe_to_records(df, ticker)

    upsert_stock_prices(db, records)

# helper to convert dataframe to list of dicts for bulk DB insertion
def dataframe_to_records(df: pd.DataFrame, ticker: str) -> list[dict]: 
    df = df.reset_index()

    records = []

    for _, row in df.iterrows(): 
        records.append({
            "ticker": ticker,
            "date": row["Date"].date(),
            "open": float(row["Open"]),
            "high": float(row["High"]),
            "low": float(row["Low"]),
            "close": float(row["Close"]),
            "volume": int(row["Volume"]),
        })
    
    return records


# helper -> does DB fully cover requested range?
def is_range_complete(db_rows, start_date, end_date):
    if not db_rows:
        return False

    db_dates = {r.date for r in db_rows}

    current = start_date
    while current <= end_date:
        if current not in db_dates:
            return False
        current += timedelta(days=1)

    return True


def determine_missing_ranges(
    start_date,
    end_date,
    min_db_date,
    max_db_date
):
    missing_ranges = []

    # No data at all
    if min_db_date is None or max_db_date is None:
        missing_ranges.append((start_date, end_date))
        return missing_ranges

    # Missing left side
    if start_date < min_db_date:
        missing_ranges.append((
            start_date,
            min_db_date - timedelta(days=1)
        ))

    # Missing right side
    if end_date > max_db_date:
        missing_ranges.append((
            max_db_date + timedelta(days=1),
            end_date
        ))

    return missing_ranges

# the flow is: request -> Redis? -> Postgres -> YFinance
def get_stock_data(db, ticker, start_date, end_date):

    # try redis cache first
    cache_key = f"{ticker.upper()}:{start_date}:{end_date}"
    cached_data = get_cache(cache_key)

    if cached_data: 
        print("Redis cache hit") 
        cached_data["source"] = "redis"
        return cached_data 
    
    print("Redis cache miss")


    # 1. Find existing DB coverage
    min_db_date, max_db_date = get_date_bounds(db, ticker)

    print(f"Requested range: {start_date} -> {end_date}")
    print(f"DB range: {min_db_date} -> {max_db_date}")

    # 2. Determine missing ranges
    missing_ranges = determine_missing_ranges(
        start_date,
        end_date,
        min_db_date,
        max_db_date
    )

    # if not missing_ranges:
    #     print("Full DB cache hit — served entirely from PostgreSQL")

    print(f"Missing ranges: {missing_ranges}")

    # 3. Fetch ONLY missing ranges
    for missing_start, missing_end in missing_ranges:

        print(f"Fetching from yfinance: {missing_start} -> {missing_end}")

        df = fetch_stock_df(
            ticker,
            missing_start,
            missing_end
        )

        if not df.empty:
            records = dataframe_to_records(df, ticker)
            upsert_stock_prices(db, records)

    # 4. Now DB should contain full range
    db_rows = get_stock_by_range(
        db,
        ticker,
        start_date,
        end_date
    )

    # 5. Return fully assembled data
    response = {
        "source": "db",
        "ticker": ticker.upper(),
        "data": [
            {
                "date": str(r.date),
                "open": r.open,
                "high": r.high,
                "low": r.low,
                "close": r.close,
                "volume": r.volume,
            }
            for r in db_rows
        ]
    }

    set_cache(cache_key, response)
    print(f"Saved to Redis: {cache_key}")
    return response


def get_stock_data_12m(db, ticker): 
    end_date = date.today()
    start_date = end_date - timedelta(days=365)
    return get_stock_data(db, ticker, start_date, end_date)




def get_market_overview_data(db, tickers):

    start_date = date.today() - timedelta(days=365)
    end_date = date.today()


    rows = get_stocks_by_range(
        db,
        tickers,
        start_date,
        end_date
    )


    return rows