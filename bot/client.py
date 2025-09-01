# bot/client.py
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv
import os

# بارگذاری متغیرهای محیطی از فایل .env
load_dotenv()

# گرفتن توکن ربات از فایل .env
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise ValueError("توکن ربات تلگرام در .env تنظیم نشده است!")

# ساخت حافظه برای FSM
storage = MemoryStorage()

# ساخت Bot و Dispatcher با DefaultBotProperties
bot_client = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher(storage=storage)
