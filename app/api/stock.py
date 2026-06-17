from fastapi import APIRouter, Depends 
from sqlalchemy.orm import Session
from datetime import date 

from app.services.market_data import get_stock_data 
from app.db.database import get_db 

router = APIRouter(
    prefix="/stock",
    tags=["Stocks"]
)

@router.get("/{ticker}")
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
