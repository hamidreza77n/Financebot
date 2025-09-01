from typing import List, Dict
from backend.crud.transactions import (
    get_summary_by_user,
    get_transactions_by_user,
    create_transaction,
)
from backend.models.models import Transaction

# افزودن تراکنش
async def add_transaction(
    db, user_id: int, type_: str, amount: float,
    category: str = "سایر", description: str = "", receipt: str = None
) -> Transaction:
    return await create_transaction(
        db=db,
        user_id=user_id,
        type_=type_,
        amount=amount,
        category=category,
        description=description,
        receipt=receipt,
    )

# خلاصه
async def get_summary(user_id: int, db) -> Dict:
    return await get_summary_by_user(db, user_id)

# لیست تراکنش‌ها
async def get_user_transactions(user_id: int, db, limit: int = 20) -> List[Dict]:
    transactions = await get_transactions_by_user(db, user_id, limit)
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
        for t in transactions
    ]
