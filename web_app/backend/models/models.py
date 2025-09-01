from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from backend.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    type = Column(String, index=True)  # income / expense
    amount = Column(Float)
    category = Column(String, default="سایر")
    description = Column(String, nullable=True)
    receipt_path = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
