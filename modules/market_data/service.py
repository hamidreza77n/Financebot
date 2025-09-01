from typing import Dict, Any, List, Optional

from modules.market_data.client import (
    fetch_latest_sync,
    fetch_latest_async,
    NavasanError,
)
from modules.market_data.models import SimpleRate, CryptoRate

USD_KEYS = ["usd_herat_sell", "usd_herat_buy", "usd_free", "usd"]
GOLD_OUNCE_KEYS = ["ons", "ounce", "gold_ounce"]
SILVER_OUNCE_KEYS = ["silver", "silver_ounce", "noghre_ounce", "ag"]

def list_available_keys_sync() -> List[str]:
    data = fetch_latest_sync()
    return sorted(list(data.keys()))

async def list_available_keys_async() -> List[str]:
    data = await fetch_latest_async()
    return sorted(list(data.keys()))

def _first_existing_key(data: Dict[str, Any], candidates: List[str]) -> Optional[str]:
    for k in candidates:
        if k in data:
            return k
    return None

def get_all_sync() -> Dict[str, Any]:
    return fetch_latest_sync()

async def get_all_async() -> Dict[str, Any]:
    return await fetch_latest_async()

def get_by_key_sync(key: str) -> Any:
    data = fetch_latest_sync()
    if key not in data:
        raise KeyError(f"کلید '{key}' یافت نشد. کلیدهای موجود: {', '.join(sorted(data.keys()))}")
    return data[key]

async def get_by_key_async(key: str) -> Any:
    data = await fetch_latest_async()
    if key not in data:
        raise KeyError(f"کلید '{key}' یافت نشد. کلیدهای موجود: {', '.join(sorted(data.keys()))}")
    return data[key]

def _safe_simple_rate(data: Dict[str, Any], keys: List[str]) -> SimpleRate:
    key = _first_existing_key(data, keys)
    if key:
        return SimpleRate(**data[key])
    # مقدار پیش‌فرض اگر کلید پیدا نشد
    return SimpleRate(value=0, change=0, time="N/A")

def get_usd_irr_sync() -> SimpleRate:
    data = fetch_latest_sync()
    return _safe_simple_rate(data, USD_KEYS)

async def get_usd_irr_async() -> SimpleRate:
    data = await fetch_latest_async()
    return _safe_simple_rate(data, USD_KEYS)

def get_gold_ounce_sync() -> SimpleRate:
    data = fetch_latest_sync()
    return _safe_simple_rate(data, GOLD_OUNCE_KEYS)

def get_silver_ounce_sync() -> SimpleRate:
    data = fetch_latest_sync()
    return _safe_simple_rate(data, SILVER_OUNCE_KEYS)

def get_crypto_sync(symbol: str) -> CryptoRate:
    data = fetch_latest_sync()
    key = symbol.lower()
    raw = data.get(key, {})
    # مقادیر پیش‌فرض برای هر فیلد لازم
    defaults = {
        "dollar_rate": 0,
        "dollar_rate_time": "N/A",
        "dollar_rate_24h_change": 0,
        "dollar_rate_24h_vol": 0,
        "dirham_rate": 0,
        "dirham_rate_time": "N/A",
        "dirham_rate_24h_change": 0,
        "dirham_rate_24h_vol": 0,
    }
    merged = {**defaults, **raw}
    return CryptoRate(**merged)

async def get_crypto_async(symbol: str) -> CryptoRate:
    data = await fetch_latest_async()
    key = symbol.lower()
    raw = data.get(key, {})
    defaults = {
        "dollar_rate": 0,
        "dollar_rate_time": "N/A",
        "dollar_rate_24h_change": 0,
        "dollar_rate_24h_vol": 0,
        "dirham_rate": 0,
        "dirham_rate_time": "N/A",
        "dirham_rate_24h_change": 0,
        "dirham_rate_24h_vol": 0,
    }
    merged = {**defaults, **raw}
    return CryptoRate(**merged)
