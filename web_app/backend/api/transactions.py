from fastapi import APIRouter, UploadFile, File, Form, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import os
from datetime import datetime
from collections import defaultdict
from typing import Optional
import aiofiles

from backend.database import AsyncSessionLocal, engine, Base
from backend.models.models import Transaction
from backend.crud.transactions import (
    create_transaction,
    get_summary_by_user,
    get_transactions_by_user,
)

router = APIRouter()

# ساخت جداول در استارت‌آپ از main.py صدا زده می‌شود
async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# مسیر ذخیره رسیدها
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # backend/
UPLOAD_DIR = os.path.join(BASE_DIR, "static", "uploads", "receipts")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# dependency
async def get_db():
    async with AsyncSessionLocal() as db:
        yield db

@router.post("/create")
async def api_create_transaction(
    user_id: int = Form(...),
    type: str = Form(...),
    amount: float = Form(...),
    category: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    receipt: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
):
    receipt_path = None
    if receipt:
        filename = f"{int(datetime.utcnow().timestamp())}_{receipt.filename}"
        file_path = os.path.join(UPLOAD_DIR, filename)
        async with aiofiles.open(file_path, "wb") as f:
            content = await receipt.read()
            await f.write(content)
        # توجه: /uploads به backend/static/uploads ماونت شده
        receipt_path = f"/uploads/receipts/{filename}"

    tx = await create_transaction(
        db=db,
        user_id=user_id,
        type_=type,
        amount=amount,
        category=category or "سایر",
        description=description,
        receipt=receipt_path,
    )
    return JSONResponse({"status": "ok", "transaction_id": tx.id, "receipt_path": receipt_path})

@router.get("/summary/{user_id}")
async def api_summary(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_summary_by_user(db, user_id)

@router.get("/list/{user_id}")
async def api_list(user_id: int, limit: int = 20, db: AsyncSession = Depends(get_db)):
    items = await get_transactions_by_user(db, user_id, limit)
    return [
        {
            "id": t.id,
            "type": t.type,
            "amount": t.amount,
            "category": t.category,
            "description": t.description,
            "receipt_path": t.receipt_path,
            "created_at": t.created_at.isoformat(),
        }
        for t in items
    ]

@router.get("/chart/{user_id}")
async def api_chart(user_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Transaction).where(Transaction.user_id == user_id)
    result = await db.execute(stmt)
    items = result.scalars().all()

    data_income = defaultdict(float)
    data_expense = defaultdict(float)

    for t in items:
        day = t.created_at.date().isoformat()
        if t.type == "income":
            data_income[day] += t.amount
        else:
            data_expense[day] += t.amount

    all_days = sorted(set(list(data_income.keys()) + list(data_expense.keys())))
    chart = {
        "labels": all_days,
        "income": [data_income.get(d, 0) for d in all_days],
        "expense": [data_expense.get(d, 0) for d in all_days],
    }
    return chart
