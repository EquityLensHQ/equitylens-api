import pandas as pd


def calculate_equity_score(df):

    latest = df.iloc[-1]

    score = 0

    factors = {}

    # -----------------
    # Trend Score
    # -----------------

    current_price = latest["close"]

    moving_average = df["close"].rolling(50).mean().iloc[-1]


    if current_price > moving_average:
        trend_score = 100
    else:
        trend_score = 50


    factors["trend"] = trend_score



    # -----------------
    # Momentum Score

    # -----------------

    rsi = calculate_rsi(df)


    if 40 <= rsi <= 60:
        momentum_score = 100

    elif rsi > 70:
        momentum_score = 40

    else:
        momentum_score = 70


    factors["momentum"] = momentum_score



    # -----------------
    # Volatility Score
    # -----------------

    volatility = df["close"].pct_change().std()


    if volatility < .02:
        volatility_score = 100
    else:
        volatility_score = 60


    factors["volatility"] = volatility_score



    final_score = (
        trend_score * .4
        +
        momentum_score * .3
        +
        volatility_score * .3
    )


    return {
        "score": round(final_score),
        "factors": factors
    }



def calculate_rsi(df, period=14):

    delta = df["close"].diff()

    gain = delta.clip(lower=0)

    loss = -delta.clip(upper=0)


    avg_gain = gain.rolling(period).mean()

    avg_loss = loss.rolling(period).mean()


    rs = avg_gain / avg_loss


    rsi = 100 - (100 / (1 + rs))


    return rsi.iloc[-1]