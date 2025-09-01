from fastapi import APIRouter, HTTPException, Query
from backend.services.investment_service import (
    add_asset, update_asset, remove_asset,
    get_assets, get_chart_data
)

router = APIRouter()

@router.get("/summary")
def investment_summary():
    try:
        return get_assets()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/chart")
def investment_chart(days: int = Query(30, ge=1, le=365)):
    try:
        return get_chart_data(days)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# چند endpoint کمکی برای تست سریع
@router.post("/add")
def add(name: str, amount: float, unit_price: float | None = None):
    add_asset(name, amount, unit_price)
    return {"ok": True}

@router.post("/update")
def update(name: str, amount: float | None = None, unit_price: float | None = None):
    update_asset(name, amount, unit_price)
    return {"ok": True}

@router.post("/remove")
def remove(name: str):
    remove_asset(name)
    return {"ok": True}
