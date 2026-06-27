"""
all database queries live here
"""

from sqlalchemy.orm import Session # db session used to run queries
from app.models.stock_price import StockPrice # table definition

from sqlalchemy.dialects.postgresql import insert
from app.db.database import SessionLocal

from sqlalchemy import func

from datetime import timedelta


#inserts a row into stock_prices DB table
def create_stock_price(
    db: Session,
    stock_data: dict
):
    # one row worth of data
    stock_price = StockPrice(**stock_data) ## ** means unpack this dictionary into keyword arguments

    db.add(stock_price) # stage the new object to be inserted into the database
    db.commit() # write the pending changes to the database permanently
    db.refresh(stock_price) # reload the object with any DB-generated values (like an auto ID)

    return stock_price # return the newly creted database record. 


def upsert_stock_prices(db: Session, records: list[dict]): 

    stmt = insert(StockPrice).values(records)

    update_dict = {
        "open": stmt.excluded.open,
        "high": stmt.excluded.high, 
        "low": stmt.excluded.low,
        "close": stmt.excluded.close,
        "volume": stmt.excluded.volume,
    }

    stmt = stmt.on_conflict_do_update(
        index_elements=["ticker", "date"],
        set_=update_dict
    )

    db.execute(stmt)
    db.commit()

def get_stock_by_ticker(db: Session, ticker: str):
    return (
        db.query(StockPrice)
        .filter(StockPrice.ticker == ticker)
        .order_by(StockPrice.date)
        .all()
    )

def get_stock_by_range(db: Session, ticker: str, start_date, end_date):
    return (
        db.query(StockPrice)
        .filter(
            StockPrice.ticker == ticker,
            StockPrice.date >= start_date,
            StockPrice.date <= end_date
        )
        .order_by(StockPrice.date)
        .all()
    )


def get_date_bounds(db, ticker: str):
    result = (
        db.query(
            func.min(StockPrice.date),
            func.max(StockPrice.date)
        )
        .filter(StockPrice.ticker == ticker)
        .first()
    )

    return result


def get_stocks_by_range(
    db: Session,
    tickers: list[str],
    start_date,
    end_date
):

    return (
        db.query(StockPrice)
        .filter(
            StockPrice.ticker.in_(tickers),
            StockPrice.date >= start_date,
            StockPrice.date <= end_date
        )
        .order_by(
            StockPrice.ticker,
            StockPrice.date
        )
        .all()
    )

# we keeping this???
def get_date_bounds_multiple(
        db,
        tickers: list[str]
): 
    return (
        db.query(
            StockPrice.ticker,
            func.min(StockPrice.date),
            func.max(StockPrice.date)
        )
        .filter(
            StockPrice.ticker.in_(tickers)
        )
        .group_by(
            StockPrice.ticker
        )
        .all()
    )
