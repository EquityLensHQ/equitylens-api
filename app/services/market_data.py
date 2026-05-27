import yfinance as yf

from app.indicators.rsi import calculate_rsi #get calculate rsi method from indicators

def get_stock_data(ticker: str): 
    df = yf.download(ticker, period="6mo")
    df.columns = df.columns.get_level_values(0)

    df = df.reset_index() 
    df["Date"] = df["Date"].astype(str)

    df["RSI"] = calculate_rsi(df["Close"])

    # clean NaN RSI rows
    df = df.dropna()

    records = []

    for _, row in df.iterrows():
        records.append({
            "Date": row["Date"],
            "Close": round(row["Close"], 2),
            "RSI": round(row["RSI"], 2),
        })

    return {
        "ticker": ticker.upper(),
        "data": records
    }