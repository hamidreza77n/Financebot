from .service import add_or_update_asset, get_asset, remove_asset, get_portfolio_summary, get_chart_data, get_history
from datetime import datetime, timedelta
import time

def test_investment_module():
    print("=== تست ماژول Investment ===")

    # اضافه کردن دارایی‌ها
    add_or_update_asset("gold", 140, 7300)
    add_or_update_asset("silver", 9.3, 130000)
    add_or_update_asset("usd", 1000, 90)

    print("\n-- دارایی‌ها بعد از اضافه کردن --")
    summary = get_portfolio_summary()
    for k, v in summary.items():
        print(f"{k}: {v}")

    # بروزرسانی یک دارایی
    add_or_update_asset("usd", 1200, 92)
    print("\n-- دارایی‌ها بعد از بروزرسانی USD --")
    summary = get_portfolio_summary()
    for k, v in summary.items():
        print(f"{k}: {v}")

    # گرفتن یک دارایی
    gold = get_asset("gold")
    print(f"\n-- اطلاعات طلا --\n{gold}")

    # حذف یک دارایی
    remove_asset("silver")
    print("\n-- دارایی‌ها بعد از حذف نقره --")
    summary = get_portfolio_summary()
    for k, v in summary.items():
        print(f"{k}: {v}")

    # تست داده نمودار
    print("\n-- داده نمودار 30 روز اخیر --")
    chart_data = get_chart_data()
    print(chart_data)

    # تاریخچه کامل
    print("\n-- تاریخچه دارایی‌ها --")
    history = get_history()
    for h in history:
        print(h)

if __name__ == "__main__":
    test_investment_module()
