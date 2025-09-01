import asyncio
import uvicorn
import sys
from pathlib import Path

# ----------------------------
# مسیر پروژه برای import ها
# ----------------------------
root_path = Path(__file__).parent.resolve()
if str(root_path) not in sys.path:
    sys.path.insert(0, str(root_path))

# ----------------------------
# utf-8 روی ویندوز
# ----------------------------
sys.stdout.reconfigure(encoding='utf-8')

# ----------------------------
# import وب‌اپ و بات
# ----------------------------
from web_app.main import app  # FastAPI
from bot.client import bot_client, dp
from bot.handlers.start import start_router
from bot.handlers.transactions import transactions_router
from bot.handlers.investments import investments_router

# اضافه کردن Router ها به Dispatcher
dp.include_router(start_router)
dp.include_router(transactions_router)
dp.include_router(investments_router)

# ----------------------------
# فانکشن اجرای وب‌اپ با uvicorn
# ----------------------------
async def run_web():
    config = uvicorn.Config(app=app, host="127.0.0.1", port=8000, log_level="info", reload=True)
    server = uvicorn.Server(config)
    await server.serve()

# ----------------------------
# فانکشن اجرای بات
# ----------------------------
async def run_bot():
    try:
        await dp.start_polling(bot_client)
    finally:
        await bot_client.session.close()

# ----------------------------
# main async
# ----------------------------
async def main():
    await asyncio.gather(
        run_web(),
        run_bot()
    )

# ----------------------------
# entrypoint
# ----------------------------
if __name__ == "__main__":
    asyncio.run(main())
