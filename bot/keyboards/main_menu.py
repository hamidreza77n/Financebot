from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("➕ تراکنش جدید", callback_data="new_transaction"),
        InlineKeyboardButton("📊 گزارش سریع", callback_data="quick_report"),
        InlineKeyboardButton("⏰ یادآوری‌ها", callback_data="reminders"),
        InlineKeyboardButton("💰 سرمایه‌گذاری", callback_data="investments"),
        InlineKeyboardButton("⚙️ تنظیمات", callback_data="settings")
    )
    return keyboard
