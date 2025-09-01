from typing import Dict, List
from backend.models.investment.investment import Investment

# singleton درون‌حافظه‌ای
investment = Investment()

def add_asset(name: str, amount: float, unit_price: float = None):
    investment.add_asset(name, amount, unit_price)

def update_asset(name: str, amount: float = None, unit_price: float = None):
    investment.update_asset(name, amount, unit_price)

def remove_asset(name: str):
    investment.remove_asset(name)

def get_assets() -> Dict:
    return investment.get_assets()

def get_asset_history() -> List[Dict]:
    return investment.get_history()

def get_chart_data(days: int = 30) -> Dict:
    return investment.get_chart(days=days)
