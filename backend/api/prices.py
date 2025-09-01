# backend/api/prices.py
from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

# مثال قیمت زنده – بعدا میشه به API واقعی متصل کرد
prices_data = {
    "gold": 7300_000,      # هر گرم طلا
    "silver": 130_000_000, # هر کیلو نقره
    "usd": 90_000          # تومان
}

@router.get("/current")
def get_prices():
    return JSONResponse(prices_data)
