import yfinance as yf

from app.indicators.rsi import calculate_rsi #get calculate rsi method from indicators

def get_stock_data(ticker: str): 
    df = yf.download(ticker, period="6mo")
    df.columns = df.columns.get_level_values(0)

    df = df.reset_index() 
    df["Date"] = df["Date"].astype(str)
    '''
    df looks like this: 
    Price        Date       Close        High         Low        Open    Volume
    0      2025-11-28  278.332886  278.482601  275.478174  276.745838  20135600
    1      2025-12-01  282.575012  282.894426  275.627928  277.494455  46587700
    2      2025-12-02  285.659271  286.867019  282.105876  282.475185  53669500
    3      2025-12-03  283.623047  288.084759  282.774617  285.669263  43538700
    4      2025-12-04  280.179443  284.201968  278.073341  283.573132  43989100
    '''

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