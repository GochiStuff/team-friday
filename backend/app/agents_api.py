from fastapi import APIRouter
from pydantic import BaseModel
from app.core.store import store

router = APIRouter()

@router.get("/pipeline")
def get_pipeline():
    """Get all active bids for the Kanban board."""
    return store.get_bids()

@router.get("/discovery")
def get_discovery_feed():
    """Get live tender opportunities."""
    return store.get_tenders()

@router.post("/discovery/{tender_id}/convert")
def convert_opportunity(tender_id: str):
    """Convert a tender from Discovery to Active Pipeline."""
    bid = store.convert_tender_to_bid(tender_id)
    if not bid:
        return {"error": "Tender not found"}
    return bid

class MoveRequest(BaseModel):
    stage: str

@router.post("/bids/{bid_id}/move")
def move_bid(bid_id: str, req: MoveRequest):
    """Move a bid to a different stage."""
    bid = store.update_bid_stage(bid_id, req.stage)
    if not bid:
        return {"error": "Bid not found"}
    return bid
