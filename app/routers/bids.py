from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import Bid, Lot, User
from app.schemas import BidIn, BidOut, bid_out

router = APIRouter(prefix="/lots/{lot_id}/bids", tags=["bids"])


def find_lot(db: Session, lot_id: int) -> Lot:
    lot = db.get(Lot, lot_id)
    if lot is None:
        raise HTTPException(404, "Lot not found")
    return lot


@router.post("", status_code=201, response_model=BidOut)
def create_bid(
    lot_id: int,
    body: BidIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    find_lot(db, lot_id)
    bid = Bid(amount=body.amount, lot_id=lot_id, user_id=user.id)
    db.add(bid)
    db.commit()
    db.refresh(bid)
    return bid_out(bid)


@router.get("", response_model=list[BidOut])
def list_bids(
    lot_id: int,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    find_lot(db, lot_id)
    bids = db.scalars(
        select(Bid).where(Bid.lot_id == lot_id).order_by(Bid.id).limit(limit).offset(offset)
    )
    return [bid_out(bid) for bid in bids]
