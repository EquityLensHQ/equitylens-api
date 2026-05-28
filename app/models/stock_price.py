"""
actual database table definition
"""

from sqlalchemy import Column, String, Date, Float, BigInteger
from app.db.base import Base

class StockPrice(Base):
    __tablename__ = "stock_prices"

    # composite primary key (ticker + date) enables UPSERT behavior
    ticker = Column(String, primary_key=True)
    date = Column(Date, primary_key=True)

    open = Column(Float, nullable=False)
    high = Column(Float, nullable=False)
    low = Column(Float, nullable=False)
    close = Column(Float, nullable=False)

    volume = Column(BigInteger, nullable=False)