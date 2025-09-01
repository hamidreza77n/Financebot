# modules/market_data/models.py
from typing import Optional, Union
from pydantic import BaseModel

Number = Union[float, int, str]

class SimpleRate(BaseModel):
    # برای اکثر نرخ‌ها در نوسان
    value: Number
    change: Optional[Number] = None
    timestamp: Optional[int] = None
    date: Optional[str] = None

class CryptoRate(BaseModel):
    # برای رمز‌ارزها—طبق مستند نوسان
    dollar_rate: Number
    dollar_rate_time: int
    dollar_rate_24h_change: Number
    dollar_rate_24h_vol: Number
    dirham_rate: Number
    dirham_rate_time: int
    dirham_rate_24h_change: Number
    dirham_rate_24h_vol: Number
