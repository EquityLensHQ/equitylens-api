"""
Connect to NeonDB
Create SQLAlchemy session
"""
import os
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL) # Opens the doorway between python code and the database

# a little factory that produces Sessions to use. A session is your database workspace.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db = SessionLocal() # creates new session.

    try:
        yield db # give the session to the path operation.
    finally:
        db.close() # close the session after the request finishes. 

 