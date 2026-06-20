"""
Stores computed fundamentals: 

ticker TEXT PRIMARY KEY
revenue_growth FLOAT
earnings_growth FLOAT
profit_margin FLOAT
debt_to_equity FLOAT
free_cash_flow FLOAT
last_updated TIMESTAMP

This prevents recomputing everyting every request
"""

