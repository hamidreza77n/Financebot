from typing import Dict, List
from backend.database import AsyncSessionLocal
from backend.modules.investment.investment import Investment


async def get_assets(user_id: int) -> Dict:
    """
    گرفتن دارایی‌های کاربر
    """
    async with AsyncSessionLocal() as db:
        inv = Investment(user_id=user_id, db=db)
        return await inv.get_assets()


async def get_chart_data(user_id: int) -> List[Dict]:
    """
    داده‌های نمودار سرمایه‌گذاری
    """
    async with AsyncSessionLocal() as db:
        inv = Investment(user_id=user_id, db=db)
        return await inv.get_chart_data()
