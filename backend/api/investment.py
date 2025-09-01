# backend/api/investment.py
from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse
from backend.services.investments import calculate_portfolio, get_portfolio_history

router = APIRouter()

# 📌 پرتفوی لحظه‌ای (محاسبه + ذخیره در تاریخچه)
@router.post("/portfolio")
def api_portfolio(
    gold: float = Query(0, description="میزان طلا به گرم"),
    silver: float = Query(0, description="میزان نقره به کیلوگرم"),
    usd: float = Query(0, description="مقدار دلار به تومان"),
):
    assets = {"gold": gold, "silver": silver, "usd": usd}
    result = calculate_portfolio(assets)
    return JSONResponse(result)


# 📌 تاریخچه پرتفوی (برای نمودار داشبورد)
@router.get("/history")
def api_history(limit: int = 30):
    history = get_portfolio_history(limit=limit)
    return JSONResponse(history)
