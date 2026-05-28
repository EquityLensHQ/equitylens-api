"""
validate API data
serialize responses
separate DB from API layer
"""

from datetime import date
from pydantic import BaseModel

# Model describes the data required to create a stock price entry
class StockPriceCreate(BaseModel):
    ticker: str
    date: date

    open: float
    high: float
    low: float
    close: float

    volume: int

# Response model that reuses all fields from StockPriceCreate
class StockPriceResponse(StockPriceCreate):
    pass