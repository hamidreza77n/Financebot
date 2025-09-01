from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from bot.keyboards.main_menu import main_menu_keyboard

start_router = Router()

@start_router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("سلام! به ربات FinanceBot خوش آمدید.", reply_markup=main_menu_keyboard())
