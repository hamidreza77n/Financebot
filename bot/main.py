# bot/main.py
import asyncio
import sys
from pathlib import Path

# ----------------------------
# رفع مشکل import
# ----------------------------
root_path = Path(__file__).parent.parent.resolve()
if str(root_path) not in sys.path:
    sys.path.insert(0, str(root_path))

# ----------------------------
# اصلاح stdout برای ویندوز و یونیکد
# ----------------------------
sys.stdout.reconfigure(encoding='utf-8')

# ----------------------------
# import های بات
# ----------------------------
from bot.client import bot_client, dp
from bot.handlers.start import start_router
from bot.handlers.transactions import transactions_router
from bot.handlers.investments import investments_router

# ----------------------------
# main
# ----------------------------
async def main():
    # اضافه کردن Router ها به Dispatcher
    dp.include_router(start_router)
    dp.include_router(transactions_router)
    dp.include_router(investments_router)

    print("Bot is running...")

    # ران بات (بدون bot_client.start())
    try:
        await dp.start_polling(bot_client)
    finally:
        await bot_client.session.close()

# ----------------------------
# entrypoint
# ----------------------------
if __name__ == "__main__":
    asyncio.run(main())
