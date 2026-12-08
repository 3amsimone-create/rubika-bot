import time
import requests
import os

TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("توکن تنظیم نشده است")

API = f"https://botapi.rubika.ir/v3/{TOKEN}/"

print("Rubika bot is starting...")
