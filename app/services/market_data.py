import yfinance as yf
import pandas as pd

from app.indicators.rsi import calculate_rsi #get calculate rsi method from indicators
from app.repositories.stock_repository import upsert_stock_prices, get_stock_by_range, get_date_bounds

from datetime import timedelta

# def get_stock_data(ticker: str): 
#     df = yf.download(ticker, period="6mo")
#     df.columns = df.columns.get_level_values(0)

#     df = df.reset_index() 
#     df["Date"] = df["Date"].astype(str)
#     '''
#     df looks like this: 
#     Price        Date       Close        High         Low        Open    Volume
#     0      2025-11-28  278.332886  278.482601  275.478174  276.745838  20135600
#     1      2025-12-01  282.575012  282.894426  275.627928  277.494455  46587700
#     2      2025-12-02  285.659271  286.867019  282.105876  282.475185  53669500
#     3      2025-12-03  283.623047  288.084759  282.774617  285.669263  43538700
#     4      2025-12-04  280.179443  284.201968  278.073341  283.573132  43989100
#     '''

#     df["RSI"] = calculate_rsi(df["Close"])

#     # clean NaN RSI rows
#     df = df.dropna()

#     records = []

#     for _, row in df.iterrows():
#         records.append({
#             "Date": row["Date"],
#             "Close": round(row["Close"], 2),
#             "RSI": round(row["RSI"], 2),
#         })

#     return {
#         "ticker": ticker.upper(),
#         "data": records
#     }


def fetch_stock_df(ticker: str, start_date, end_date):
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
    df = fetch_stock_df(ticker, period)

    if df.empty:
        return

    records = dataframe_to_records(df, ticker)

    upsert_stock_prices(db, records)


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

# def get_stock_data(ticker: str):
#     df = fetch_stock_df(ticker)

#     df["RSI"] = calculate_rsi(df["Close"])
#     df = df.dropna()

#     return {
#         "ticker": ticker.upper(),
#         "data": df.to_dict(orient="records")
#     }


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

# def get_stock_data(db, ticker: str, start_date ="2024-01-01", end_date="2024-01-31"):
#     # 1. CHECK DB FIRST
#     db_rows = get_stock_by_range(db, ticker, start_date, end_date)

#     # 2. IF FULL COVERAGE → RETURN DB
#     if db_rows and is_range_complete(db_rows, start_date, end_date):
#         return {
#             "source": "db",
#             "ticker": ticker.upper(),
#             "data": [
#                 {
#                     "date": r.date,
#                     "open": r.open,
#                     "high": r.high,
#                     "low": r.low,
#                     "close": r.close,
#                     "volume": r.volume,
#                 }
#                 for r in db_rows
#             ]
#         }

#     # 3. OTHERWISE FETCH FROM YFINANCE (FULL RANGE FOR NOW)
#     df = fetch_stock_df(ticker, start_date, end_date)

#     if df.empty:
#         return {"error": "No data found"}

#     # 4. UPSERT INTO DB (fills cache)
#     records = dataframe_to_records(df, ticker)
#     upsert_stock_prices(db, records)

#     # 5. RETURN FRESH DATA
#     return {
#         "source": "yfinance",
#         "ticker": ticker.upper(),
#         "data": df.to_dict(orient="records")
#     }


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

def get_stock_data(db, ticker, start_date, end_date):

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
    if not missing_ranges:
        print("Full DB cache hit — served entirely from PostgreSQL")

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
    return {
        "source": "db",
        "ticker": ticker.upper(),
        "data": [
            {
                "date": r.date,
                "open": r.open,
                "high": r.high,
                "low": r.low,
                "close": r.close,
                "volume": r.volume,
            }
            for r in db_rows
        ]
    }