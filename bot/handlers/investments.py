from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

investments_router = Router()

@investments_router.message(Command("portfolio"))
async def cmd_portfolio(message: Message):
    await message.answer("تحلیل سبد سرمایه‌گذاری شما:\nطلا: 60%\nنقره: 40%\nپول نقد: 0%")
