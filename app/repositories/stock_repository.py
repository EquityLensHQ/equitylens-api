"""
all database queries live here
"""

from sqlalchemy.orm import Session # db session used to run queries
from app.models.stock_price import StockPrice # table definition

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
