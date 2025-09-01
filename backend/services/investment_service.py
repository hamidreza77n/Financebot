from backend.services.investments import calculate_portfolio, get_portfolio_history

def get_assets(user_assets: dict):
    """دریافت پرتفوی لحظه‌ای"""
    return calculate_portfolio(user_assets)

def get_chart_data(limit: int = 30):
    """دریافت تاریخچه پرتفوی برای رسم نمودار"""
    return get_portfolio_history(limit=limit)
