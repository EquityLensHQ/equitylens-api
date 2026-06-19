from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.watchlist import Watchlist
from app.schemas.watchlist import WatchlistCreate
from app.core.deps import get_current_user

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])


# CREATE
@router.post("")
def add_to_watchlist(
    request: WatchlistCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    item = Watchlist(
        user_id=user.id,
        ticker=request.ticker.upper()
    )

    db.add(item)

    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Ticker already in watchlist"
        )

    db.refresh(item)

    return item


# GET ALL
@router.get("")
def get_watchlist(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    items = db.query(Watchlist)\
        .filter(Watchlist.user_id == user.id)\
        .all()

    return items


# DELETE
@router.delete("/{watchlist_id}")
def delete_watchlist_item(
    watchlist_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    item = db.query(Watchlist)\
        .filter(
            Watchlist.id == watchlist_id,
            Watchlist.user_id == user.id
        )\
        .first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    db.delete(item)
    db.commit()

    return {"message": "Deleted"}