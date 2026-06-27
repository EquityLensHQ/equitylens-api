from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.market_snapshot_service import build_market_snapshot


router = APIRouter(
    prefix="/macro-stats",
    tags=["Macro Stats"]
)


@router.get("/")
def get_macro_stats(
    db: Session = Depends(get_db)
):

    data = build_market_snapshot(db)

    return {
        "status": "success",
        "data": data
    }