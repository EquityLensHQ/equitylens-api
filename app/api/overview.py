from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from app.services.overview_service import build_overview
from app.services.market_snapshot_service import build_market_snapshot
from app.db.database import get_db


router = APIRouter(
    prefix="/overview",
    tags=["Overview"]
    )


@router.get("/")
def get_market_overview(
    db: Session = Depends(get_db)
):

    data = build_overview(db)
    #data = build_market_snapshot(db)

    return {
        "status": "success",
        "data": data
    }