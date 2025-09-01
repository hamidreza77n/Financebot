from sqlalchemy.orm import Session
from backend.models.models import Transaction
from datetime import datetime
from collections import defaultdict

def create_transaction(db: Session, user_id: int, type_: str, amount: float, category: str, description: str = None, receipt: str = None):
    tx = Transaction(
        user_id=user_id,
        type=type_,
        amount=amount,
        category=category,
        description=description,
        receipt_path=receipt
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx

def get_transactions_by_user(db: Session, user_id: int, limit: int = 20):
    return db.query(Transaction).filter(Transaction.user_id == user_id).order_by(Transaction.created_at.desc()).limit(limit).all()

def get_summary_by_user(db: Session, user_id: int):
    items = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    summary = {"income": 0.0, "expense": 0.0, "categories": defaultdict(float)}
    for t in items:
        if t.type == "income":
            summary["income"] += t.amount
        else:
            summary["expense"] += t.amount
        summary["categories"][t.category] += t.amount

    # ✅ تبدیل categories به dict قبل از ریترن
    return {
        "income": summary["income"],
        "expense": summary["expense"],
        "categories": dict(summary["categories"])
    }
