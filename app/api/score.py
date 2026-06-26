"""
EquityLens rating

GET /score/{ticker}
"""

from fastapi import APIRouter, Depends
from app.services.market_data import get_stock_data
from app.services.score_service import calculate_equity_score
from datetime import date
from app.db.database import get_db
from sqlalchemy.orm import Session
import pandas as pd

router = APIRouter(
    prefix="/score",
    tags=["Score"]
    )

@router.get("/{ticker}")
def get_score(
    ticker: str,
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db)
    ): 

    response = get_stock_data(db, ticker, start_date, end_date)

    df = pd.DataFrame(response["data"])

    result = calculate_equity_score(df)

    return {
        "ticker": ticker.upper(),
        **result
    }

