'''
Run this file to create tables in the database
Use this command from root to run this file: 
python -m app.db.init_db
'''

from app.db.base import Base
from app.db.database import engine

from app.models.stock_price import StockPrice # needed so that the class definition runs (it is a necessary side effect)

print("Checking / creating database tables...")

Base.metadata.create_all(bind=engine) # creates tables in PostgreSQL database

print("Schema is up to date (tables ensured)")