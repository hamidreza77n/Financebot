import subprocess
import sys
from pathlib import Path

# مسیر backend
BACKEND_DIR = Path(__file__).parent.resolve()

# فایل لاگ خروجی
LOG_FILE = BACKEND_DIR / "test_run.log"

def main():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        print(f"Starting backend test... Logs will be saved in {LOG_FILE}")
        # اجرای uvicorn
        process = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "main:app", "--reload", "--host", "127.0.0.1", "--port", "8000"],
            cwd=BACKEND_DIR,
            stdout=f,
            stderr=subprocess.STDOUT,
        )
        try:
            print("Backend running... Press CTRL+C to stop test.")
            process.wait()
        except KeyboardInterrupt:
            print("Stopping backend test...")
            process.terminate()
            process.wait()
            print("Test finished. Check test_run.log for details.")

if __name__ == "__main__":
    main()
