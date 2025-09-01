from typing import Dict, List, Optional
from datetime import datetime
from .models import Asset, Portfolio, AssetHistory

# نمونه اولیه پرتفولیو
portfolio = Portfolio()

# اضافه کردن یا بروزرسانی دارایی
def add_or_update_asset(name: str, amount: float, unit_price: float):
    if name in portfolio.assets:
        asset = portfolio.assets[name]
        asset.amount = amount
        asset.unit_price = unit_price
        asset.last_updated = datetime.utcnow()
    else:
        portfolio.assets[name] = Asset(name=name, amount=amount, unit_price=unit_price)
    save_history()

# گرفتن مقدار یک دارایی
def get_asset(name: str) -> Optional[Asset]:
    return portfolio.assets.get(name)

# حذف یک دارایی
def remove_asset(name: str):
    if name in portfolio.assets:
        del portfolio.assets[name]
        save_history()

# گرفتن خلاصه کلی پرتفولیو
def get_portfolio_summary() -> Dict[str, float]:
    summary = {name: asset.value() for name, asset in portfolio.assets.items()}
    summary["total"] = portfolio.total_value()
    return summary

# ذخیره وضعیت فعلی در تاریخچه
def save_history():
    snapshot = {name: asset.amount for name, asset in portfolio.assets.items()}
    portfolio.history.append(AssetHistory(timestamp=datetime.utcnow(), assets=snapshot))

# داده نمودار برای وب اپ (30 روز اخیر)
def get_chart_data(days: int = 30) -> Dict[str, List[float]]:
    from collections import defaultdict
    import datetime

    data: Dict[str, List[float]] = defaultdict(list)
    now = datetime.datetime.utcnow()
    cutoff = now - datetime.timedelta(days=days)

    # فیلتر تاریخچه
    relevant_history = [h for h in portfolio.history if h.timestamp >= cutoff]

    for h in relevant_history:
        for name, amount in h.assets.items():
            data[name].append(amount)
        data["total"].append(sum(h.assets.values()))
    labels = [h.timestamp.date().isoformat() for h in relevant_history]

    return {"labels": labels, "data": data}

# بازگردانی کل تاریخچه
def get_history() -> List[AssetHistory]:
    return portfolio.history
