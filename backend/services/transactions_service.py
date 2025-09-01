# backend/services/transactions_service.py
from backend.crud.transactions import get_summary_by_user, get_transactions_by_user
from backend.database import SessionLocal

def get_user_transactions(user_id: int):
    db = SessionLocal()
    try:
        return get_transactions_by_user(db, user_id)
    finally:
        db.close()

def get_summary(user_id: int):
    db = SessionLocal()
    try:
        return get_summary_by_user(db, user_id)
    finally:
        db.close()
