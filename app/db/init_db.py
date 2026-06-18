'''
Run this file to create tables in the database
Use this command from root to run this file: 
python -m app.db.init_db
'''

from app.db.base import Base
from app.db.database import engine

#import the models that need to be created in the database. This is a necessary side effect of importing these modules. If you don't import them, the class definitions won't run and the tables won't be created.
from app.models.stock_price import StockPrice # needed so that the class definition runs (it is a necessary side effect)
from app.models.user import User 
from app.models.watchlist import Watchlist

print("Checking / creating database tables...")

Base.metadata.create_all(bind=engine) # creates tables in PostgreSQL database

print("Schema is up to date (tables ensured)")