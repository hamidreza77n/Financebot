# modules/market_data/client.py
import os
import time
from typing import Dict, Any, Optional

import httpx
from dotenv import load_dotenv

load_dotenv()

NAVASAN_API_KEY = os.getenv("NAVASAN_API_KEY")
BASE_URL = "http://api.navasan.tech/latest/"

if not NAVASAN_API_KEY:
    raise ValueError("NAVASAN_API_KEY در فایل .env تنظیم نشده است!")

# کش ساده با TTL برای کاهش تعداد درخواست‌ها
_CACHE: Dict[str, Any] = {"data": None, "ts": 0.0}
CACHE_TTL_SECONDS = 30  # تنظیم‌پذیر

class NavasanError(RuntimeError):
    pass

def _build_url() -> str:
    return f"{BASE_URL}?api_key={NAVASAN_API_KEY}"

def _validate_response_json(js: Any) -> Dict[str, Any]:
    if not isinstance(js, dict):
        raise NavasanError("فرمت پاسخ API نوسان معتبر نیست (انتظار dict).")
    # در صورت وجود پیام خطا از سمت سرویس:
    if "message" in js and not js.get("success", True):
        raise NavasanError(f"خطای API نوسان: {js.get('message')}")
    return js

def fetch_latest_sync(force_refresh: bool = False, timeout: float = 10.0) -> Dict[str, Any]:
    """
    نسخه همگام (sync) برای دریافت داده‌ها، با کش داخلی.
    """
    now = time.time()
    if not force_refresh and _CACHE["data"] is not None and (now - _CACHE["ts"] < CACHE_TTL_SECONDS):
        return _CACHE["data"]

    url = _build_url()
    try:
        with httpx.Client(timeout=timeout) as client:
            r = client.get(url)
            r.raise_for_status()
            js = r.json()
            js = _validate_response_json(js)
    except httpx.HTTPError as e:
        raise NavasanError(f"عدم دسترسی به API نوسان: {e}") from e

    _CACHE["data"] = js
    _CACHE["ts"] = now
    return js

async def fetch_latest_async(force_refresh: bool = False, timeout: float = 10.0) -> Dict[str, Any]:
    """
    نسخه ناهمگام (async) برای دریافت داده‌ها، با کش داخلی.
    """
    now = time.time()
    if not force_refresh and _CACHE["data"] is not None and (now - _CACHE["ts"] < CACHE_TTL_SECONDS):
        return _CACHE["data"]

    url = _build_url()
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            r = await client.get(url)
            r.raise_for_status()
            js = r.json()
            js = _validate_response_json(js)
    except httpx.HTTPError as e:
        raise NavasanError(f"عدم دسترسی به API نوسان: {e}") from e

    _CACHE["data"] = js
    _CACHE["ts"] = now
    return js
