# modules/market_data/test_run.py
import traceback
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
import datetime

log_file = "market_data_test_log.txt"

def log_result(msg: str):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {msg}\n")
    print(msg)

def run_test(func, *args, **kwargs):
    try:
        result = func(*args, **kwargs)
        log_result(f"✅ {func.__name__} passed: {result}")
    except NavasanError as e:
        log_result(f"❌ {func.__name__} failed with NavasanError: {e}")
    except Exception as e:
        log_result(f"❌ {func.__name__} failed with Exception: {e}")
        log_result(traceback.format_exc())

def main():
    log_result("=== Starting Market Data Tests ===")

    run_test(list_available_keys_sync)
    run_test(get_all_sync)

    # تست نرخ‌ها بر اساس key های موجود
    keys = []
    try:
        keys = list_available_keys_sync()
    except:
        pass

    for key in keys:
        run_test(get_by_key_sync, key)

    run_test(get_usd_irr_sync)
    run_test(get_gold_ounce_sync)
    run_test(get_silver_ounce_sync)

    # تست چند ارز دیجیتال نمونه
    for crypto_symbol in ["BTC", "ETH", "USDT"]:
        run_test(get_crypto_sync, crypto_symbol)

    log_result("=== Finished Market Data Tests ===")

if __name__ == "__main__":
    main()
