from modules.investment.investment import Investment

print("=== تست ماژول Investment ===\n")

inv = Investment()

# اضافه کردن دارایی‌ها
inv.add_asset("gold", 140, 7300)
inv.add_asset("silver", 9.3, 13000)
inv.add_asset("usd", 1000)
print("-- دارایی‌ها بعد از اضافه کردن --")
print(inv.get_assets())

# بروزرسانی USD
inv.update_asset("usd", amount=1200)
print("\n-- دارایی‌ها بعد از بروزرسانی USD --")
print(inv.get_assets())

# داده‌های طلا
gold_data = inv.get_asset("gold")
print("\n-- اطلاعات طلا --")
print(gold_data)

# حذف نقره
inv.remove_asset("silver")
print("\n-- دارایی‌ها بعد از حذف نقره --")
print(inv.get_assets())

# داده نمودار
chart = inv.get_chart(days=30)
print("\n-- داده نمودار 30 روز اخیر --")
print(chart)

# تاریخچه
history = inv.get_history()
print("\n-- تاریخچه دارایی‌ها --")
for h in history:
    print(h)
