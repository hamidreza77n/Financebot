from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

from backend.api.transactions import router as transactions_router
from backend.api.prices import router as prices_router   # ✅ اصلاح شد

app = FastAPI(title="FinanceBot Backend")

# اطمینان از وجود مسیر استاتیک
os.makedirs("backend/static/uploads/receipts", exist_ok=True)

# Mount static directory for receipts
app.mount("/static", StaticFiles(directory="backend/static"), name="static")

# Include routers
app.include_router(transactions_router, prefix="/transactions", tags=["Transactions"])
app.include_router(prices_router, prefix="/prices", tags=["Prices"])

# Root endpoint
@app.get("/")
def root():
    return {"message": "FinanceBot Backend is running"}
