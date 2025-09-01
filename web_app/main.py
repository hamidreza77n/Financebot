from pathlib import Path
import sys
import os

# ----------------------------
# اضافه کردن مسیرها
# ----------------------------
project_root = Path(__file__).parent.resolve()          # web_app/
backend_root = project_root / "backend"

for p in (str(project_root), str(backend_root)):
    if p not in sys.path:
        sys.path.insert(0, p)

# ----------------------------
# FastAPI و تنظیمات
# ----------------------------
from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

# DB
from backend.database import AsyncSessionLocal, engine
from sqlalchemy.ext.asyncio import AsyncSession

# API Routers
from backend.api import transactions as tx_api
from backend.api import investment as inv_api

# Services
from backend.services.transactions_service import get_summary, get_user_transactions
from backend.services.investment_service import get_assets, get_chart_data

# برای ساخت جداول در استارت‌آپ
from backend.api.transactions import init_models as init_db_models

app = FastAPI(title="FinanceBot Web Dashboard")

# Static for UI
app.mount("/static", StaticFiles(directory=project_root / "frontend" / "static"), name="static")

# Static for uploads (رسیدها)
# مسیر URL: /uploads/receipts/<file>
app.mount("/uploads", StaticFiles(directory=backend_root / "static" / "uploads"), name="uploads")

templates = Jinja2Templates(directory=project_root / "frontend" / "templates")

# Dependency: گرفتن سشن Async
async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as db:
        yield db

# ثبت روترهای API
app.include_router(tx_api.router, prefix="/api/transactions", tags=["Transactions"])
app.include_router(inv_api.router, prefix="/api/investment", tags=["Investment"])

# ساخت جداول در استارت‌آپ
@app.on_event("startup")
async def on_startup():
    await init_db_models()

# صفحه داشبورد تراکنش‌ها
@app.get("/")
async def dashboard(request: Request, user_id: int = 1, db: AsyncSession = Depends(get_db)):
    summary = await get_summary(user_id, db)
    transactions = await get_user_transactions(user_id, db, limit=50)
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "summary": summary,
        "transactions": transactions
    })

# صفحه داشبورد سرمایه‌گذاری
@app.get("/investment")
async def investment_page(request: Request, user_id: int = 1):
    assets = get_assets()          # در این سناریو درون‌حافظه‌ای است و user_id نمی‌گیرد
    chart = get_chart_data(days=30)
    return templates.TemplateResponse("investment.html", {
        "request": request,
        "assets": assets,
        "chart": chart
    })
