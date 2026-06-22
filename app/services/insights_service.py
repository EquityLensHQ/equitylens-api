"""
Calculates insights
"""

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

def calculate_volatility():
    pass

def check_moving_average():
    pass
    
def check_new_high():
    pass
    
def check_volume_spike():
    pass


def generate_insights(ticker, data):
    
    insights = [] # mysterious list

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

    return insights


    