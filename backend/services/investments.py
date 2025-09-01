from datetime import datetime
from backend.services.prices import get_live_prices

# تاریخچه پرتفوی (فعلاً در حافظه – بعداً میشه به DB وصلش کرد)
portfolio_history = []


def calculate_portfolio(user_assets: dict) -> dict:
    """
    user_assets: dict = {"gold": grams, "silver": kg, "usd": amount_in_toman}
    return: dict with allocation % + values
    """
    prices = get_live_prices()

    # محاسبه ارزش ریالی دارایی‌ها
    gold_value = user_assets.get("gold", 0) * prices["gold"]
    silver_value = user_assets.get("silver", 0) * prices["silver"]
    usd_value = user_assets.get("usd", 0)

    total_value = gold_value + silver_value + usd_value

    if total_value == 0:
        return {
            "values": {"gold": 0, "silver": 0, "usd": 0, "total": 0},
            "allocation": {"gold": 0, "silver": 0, "usd": 0},
        }

    allocation = {
        "gold": round(gold_value / total_value * 100, 2),
        "silver": round(silver_value / total_value * 100, 2),
        "usd": round(usd_value / total_value * 100, 2),
    }

    result = {
        "values": {
            "gold": gold_value,
            "silver": silver_value,
            "usd": usd_value,
            "total": total_value,
        },
        "allocation": allocation,
    }

    # ذخیره در تاریخچه
    portfolio_history.append({
        "timestamp": datetime.now().isoformat(),
        "values": result["values"],
        "allocation": result["allocation"],
    })

    return result


def get_portfolio_history(limit: int = 30):
    """آخرین n رکورد تاریخچه پرتفوی"""
    return portfolio_history[-limit:]
