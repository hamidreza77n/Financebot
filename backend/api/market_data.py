# backend/api/market_data.py
from fastapi import APIRouter, HTTPException
from modules.market_data.service import (
    get_all_sync,
    list_available_keys_sync,
    get_by_key_sync,
    get_usd_irr_sync,
    get_crypto_sync,
    get_gold_ounce_sync,
    get_silver_ounce_sync,
)
from modules.market_data.client import NavasanError
from pydantic import BaseModel

router = APIRouter(prefix="/market", tags=["market-data"])

# تابع کمکی برای اطمینان از مدل Pydantic یا dict
def safe_model_dump(data):
    if isinstance(data, BaseModel):
        return data.model_dump()
    return data

@router.get("/keys")
def api_keys():
    try:
        return {"keys": list_available_keys_sync()}
    except NavasanError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/latest")
def api_latest():
    try:
        return get_all_sync()
    except NavasanError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/rate/{key}")
def api_rate_by_key(key: str):
    try:
        return {"key": key, "data": safe_model_dump(get_by_key_sync(key))}
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except NavasanError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/usd")
def api_usd():
    try:
        rate = get_usd_irr_sync()
        return {"key": "USD", "data": safe_model_dump(rate)}
    except (KeyError, NavasanError) as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/gold-oz")
def api_gold_ounce():
    try:
        rate = get_gold_ounce_sync()
        return {"key": "gold_ounce", "data": safe_model_dump(rate)}
    except (KeyError, NavasanError) as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/silver-oz")
def api_silver_ounce():
    try:
        rate = get_silver_ounce_sync()
        return {"key": "silver_ounce", "data": safe_model_dump(rate)}
    except (KeyError, NavasanError) as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/crypto/{symbol}")
def api_crypto(symbol: str):
    try:
        rate = get_crypto_sync(symbol)
        return {"symbol": symbol.lower(), "data": safe_model_dump(rate)}
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except NavasanError as e:
        raise HTTPException(status_code=502, detail=str(e))
