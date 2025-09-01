import os

# مسیر ریشه پروژه
ROOT = os.path.join(os.getcwd(), "FinanceBot")

# ساختار پروژه طبق سناریو
structure = {
    "backend": [
        "__init__.py",
        "config.py",
        "database.py",
        "main.py",
        "models/__init__.py",
        "schemas/__init__.py",
        "crud/__init__.py",
        "crud/transactions.py",
        "crud/users.py",
        "api/__init__.py",
        "api/transactions.py",
        "api/users.py",
        "api/budgets.py",
        "api/notifications.py",
        "services/__init__.py",
        "services/transactions.py",
        "services/prices.py",
        "services/investments.py",
        "services/notifications.py",
        "services/scheduler.py",
        "static/uploads/receipts",
        "templates/dashboard.html"
    ],
    "bot": [
        "__init__.py",
        "client.py",
        "main.py",
        "handlers/__init__.py",
        "handlers/transactions.py",
        "handlers/investments.py",
        "handlers/start.py",
        "keyboards/__init__.py",
        "keyboards/main_menu.py",
        "routers/__init__.py",
        "routers/transactions.py",
        "routers/user.py",
        "states/__init__.py"
    ],
    "web_app": [
        "__init__.py",
        "main.py",
        "frontend/__init__.py",
        "frontend/static/style.css",
        "frontend/templates/dashboard.html"
    ],
    "modules": [
        "__init__.py",
        "investment/__init__.py",
        "market_data/__init__.py"
    ],
    "utils": ["__init__.py"],
    "tests": ["__init__.py"],
    "database/migrations": ["__init__.py"],
    "logs": ["telegram_bot.log", "web_app.log"],
}

# تابع ایجاد پوشه‌ها و فایل‌ها
def create_structure(base, struct):
    for folder, files in struct.items():
        folder_path = os.path.join(base, folder)
        os.makedirs(folder_path, exist_ok=True)
        for f in files:
            file_path = os.path.join(folder_path, f)
            dir_of_file = os.path.dirname(file_path)
            if not os.path.exists(dir_of_file):
                os.makedirs(dir_of_file, exist_ok=True)
            if not os.path.exists(file_path):
                if f.endswith(".log"):
                    open(file_path, "a").close()  # فایل خالی لاگ
                elif f.endswith(".html") or f.endswith(".css"):
                    open(file_path, "w", encoding="utf-8").close()
                else:
                    open(file_path, "w").close()
    print(f"✅ ساختار پروژه در مسیر {base} کامل شد!")

# اجرا
create_structure(ROOT, structure)
