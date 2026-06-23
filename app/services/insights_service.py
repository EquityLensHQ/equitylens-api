"""
Calculates insights
"""

import math

def calculate_price_change(data): 
    """
    Calculate percentage change from first price to latest price.
    """

    if not data or len(data) < 2: 
        return None
    
    starting_price = data[0]["close"] # get the first price
    ending_price = data[-1]["close"] # get the last price

    percent_change = ((ending_price - starting_price) / starting_price) * 100

    return round(percent_change, 2) # round to hundredths place

# How much does this stock move day-to-day?
def calculate_volatility(data):
    """
    Measures how volatile the stock is using std dev of daily returns.
    """
    if not data or len(data) < 2:
        return None

    returns = []

    for i in range(1, len(data)):
        prev = data[i - 1]["close"]
        curr = data[i]["close"]

        if prev != 0:
            returns.append((curr - prev) / prev)

    if not returns:
        return None

    mean = sum(returns) / len(returns)
    variance = sum((r - mean) ** 2 for r in returns) / len(returns)

    return round(math.sqrt(variance) * 100, 2)  # percent volatility

# Is trend bullish or bearish?
def check_moving_average(data):
    """
    Checks short-term vs long-term trend.
    """
    if len(data) < 20:
        return None

    closes = [d["close"] for d in data]

    short_window = closes[-10:]
    long_window = closes[-20:]

    short_ma = sum(short_window) / len(short_window)
    long_ma = sum(long_window) / len(long_window)

    if short_ma > long_ma:
        return "bullish"
    elif short_ma < long_ma:
        return "bearish"
    else:
        return "neutral"
    
# Is price breaking resistance
def check_new_high(data):
    """
    Checks if latest price is near recent high.
    """
    if not data:
        return None

    closes = [d["close"] for d in data]

    recent_high = max(closes[:-1])  # exclude last
    latest = closes[-1]

    if latest >= recent_high:
        return True

    return False
    
# is the unusual interest / attention
def check_volume_spike(data):
    """
    Detects abnormal volume activity.
    """
    if len(data) < 10:
        return None

    volumes = [d["volume"] for d in data]

    avg_volume = sum(volumes[:-1]) / len(volumes[:-1])
    latest_volume = volumes[-1]

    if avg_volume == 0:
        return None

    if latest_volume > avg_volume * 1.5:
        return True

    return False


def generate_insights(ticker, data):
    
    insights = [] # mysterious list

    # 1. Price change
    price_change = calculate_price_change(data) # a value like 20.14
    # Only proceed if a valid price change was computed
    if price_change is not None: 
        # Handle positive price movement
        if price_change > 0:
            message = (
                f"{ticker} is up {price_change}% "
                "over the selected period."
            )
        else: 
            message = (
                f"{ticker} is down "
                f"{abs(price_change)}%"
                "over the selected period."
            )
        insights.append({
            "type": "performance",
            "message": message
        })

    # 2. Volatility
    volatility = calculate_volatility(data)
    if volatility is not None:
        insights.append({
            "type": "volatility",
            "message": f"{ticker} volatility is {volatility}% over the period."
        }) 

    # 3. Moving average
    ma_signal = check_moving_average(data)
    if ma_signal:
        insights.append({
            "type": "trend",
            "message": f"{ticker} is showing a {ma_signal} short-term trend."
        })

    # 4. New high
    if check_new_high(data):
        insights.append({
            "type": "breakout",
            "message": f"{ticker} is trading near a recent high."
        })

    # 5. Volume spike
    if check_volume_spike(data):
        insights.append({
            "type": "volume",
            "message": f"{ticker} is experiencing unusual volume activity."
        })


    
    

    return insights


    