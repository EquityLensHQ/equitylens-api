"""
what is happening right now

/insights/AAPL

"""

from fastapi import APIRouter, Depends
from app.services.insights_service import generate_insights 
from app.schemas.insights import InsightResponse 
from app.services.market_data import get_stock_data
from app.db.database import get_db
from datetime import date
from sqlalchemy.orm import Session


router = APIRouter(
    prefix="/insights",
    tags=["Insights"]
)

@router.get("/{ticker}", response_model=InsightResponse)
def get_insights(
    ticker: str,
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db)
    ): 
    # Returns JSON containing a field 'data' of stock data
    stock_data = get_stock_data(
        db,
        ticker,
        start_date,
        end_date
        # add other required parameters here
    )

    insights = generate_insights(
        ticker, 
        stock_data["data"] 
    )

    return {
        "ticker": ticker, 
        "insights": insights
    }

