from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field

class Asset(BaseModel):
    name: str                 # نام دارایی: gold, silver, usd
    amount: float             # مقدار فعلی دارایی
    unit_price: float         # قیمت هر واحد (مثلاً دلار، گرم طلا، اونس نقره)
    last_updated: datetime = Field(default_factory=datetime.utcnow)

    def value(self) -> float:
        """ارزش فعلی دارایی"""
        return self.amount * self.unit_price

class AssetHistory(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    assets: Dict[str, float]  # مقدار هر دارایی در آن زمان

class Portfolio(BaseModel):
    assets: Dict[str, Asset] = {}
    history: List[AssetHistory] = []

    def total_value(self) -> float:
        """محاسبه کل ارزش دارایی‌ها"""
        return sum(asset.value() for asset in self.assets.values())
