from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.models.models import Transaction
from collections import defaultdict

# ایجاد تراکنش جدید
async def create_transaction(
    db: AsyncSession,
    user_id: int,
    type_: str,
    amount: float,
    category: str,
    description: str = None,
    receipt: str = None
):
    tx = Transaction(
        user_id=user_id,
        type=type_,
        amount=amount,
        category=category,
        description=description,
        receipt_path=receipt
    )
    db.add(tx)
    await db.commit()
    await db.refresh(tx)
    return tx

# گرفتن لیست تراکنش‌ها
async def get_transactions_by_user(db: AsyncSession, user_id: int, limit: int = 20):
    stmt = (
        select(Transaction)
        .where(Transaction.user_id == user_id)
        .order_by(Transaction.created_at.desc())
        .limit(limit)
    )
    result = await db.execute(stmt)
    return result.scalars().all()

# گرفتن خلاصه تراکنش‌ها
async def get_summary_by_user(db: AsyncSession, user_id: int):
    stmt = select(Transaction).where(Transaction.user_id == user_id)
    result = await db.execute(stmt)
    items = result.scalars().all()

    summary = {"income": 0.0, "expense": 0.0, "categories": defaultdict(float)}

    for t in items:
        if t.type == "income":
            summary["income"] += t.amount
        else:
            summary["expense"] += t.amount
        summary["categories"][t.category] += t.amount

    return {
        "income": summary["income"],
        "expense": summary["expense"],
        "categories": dict(summary["categories"])
    }
