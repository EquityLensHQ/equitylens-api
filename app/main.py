from fastapi import FastAPI, Depends #builds the API
from fastapi.middleware.cors import CORSMiddleware
from app.services.market_data import get_stock_data
from sqlalchemy.orm import Session
from datetime import date

from app.db.database import get_db

app = FastAPI(title="EquityLens API")

# tells FastAPI which frontends are allowed to use this app
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://equitylens-web.vercel.app"
    ], # only allow EquityLens frontend call the API
    allow_credentials=True, 
    allow_methods=["*"], # allows all HTTP methods (GET, POST, PUT, DELETE, ect.)
    allow_headers=["*"], # allows any custom headers the frontend sends. 
)


@app.get("/")
def root():
    return {"message": "EquityLens API running"}

@app.get("/stock/{ticker}")
def stock_data(
    ticker: str,
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db)
):
    return get_stock_data(
        db,
        ticker,
        start_date,
        end_date
    )