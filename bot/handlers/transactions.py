from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
import httpx
from bot.client import dp

transactions_router = Router()

WEBAPP_URL = "http://127.0.0.1:8000/api/transactions/create"  # endpoint وب‌اپ

@transactions_router.message(Command("report"))
async def cmd_report(message: Message):
    await message.answer("گزارش سریع شما:\nدرآمد امروز: 0\nهزینه امروز: 0\nدرآمد این ماه: 0\nهزینه این ماه: 0")

@transactions_router.message(Command("setbudget"))
async def cmd_set_budget(message: Message):
    await message.answer("لطفا بودجه برای دسته مورد نظر را وارد کنید.")

@transactions_router.message(Command("reminder"))
async def cmd_reminder(message: Message):
    await message.answer("مدیریت یادآوری‌ها فعال شد.")


# -----------------------------
# ارسال تراکنش به وب‌اپ
# -----------------------------
@transactions_router.message(Command("addtx"))
async def cmd_add_transaction(message: Message):
    # مثال: کاربر باید متن رو با فرمت زیر وارد کنه:
    # /addtx income 1000 حقوق "دستمزد مرداد"
    try:
        parts = message.text.split(maxsplit=4)
        type_ = parts[1]          # income یا expense
        amount = float(parts[2])  # مبلغ
        category = parts[3]        # دسته‌بندی
        description = parts[4] if len(parts) > 4 else None
    except Exception as e:
        await message.answer("فرمت اشتباه است. مثال:\n/addtx income 1000 حقوق توضیحات اختیاری")
        return

    data = {
        "user_id": 1,  # در نسخه آزمایشی، شناسه کاربر ثابت
        "type": type_,
        "amount": amount,
        "category": category,
        "description": description
    }

    async with httpx.AsyncClient() as client:
        resp = await client.post(WEBAPP_URL, data=data)
        if resp.status_code == 200:
            await message.answer(f"تراکنش با موفقیت ثبت شد ✅")
        else:
            await message.answer(f"خطا در ثبت تراکنش ❌\n{resp.text}")
