# backend/services/prices.py
import requests

def get_live_prices():
    # نمونه اتصال به API واقعی
    try:
        # response = requests.get("YOUR_API_URL")
        # data = response.json()
        # return data
        return {
            "gold": 7300_000,
            "silver": 130_000_000,
            "usd": 90_000
        }
    except:
        return {"gold":0, "silver":0, "usd":0}
