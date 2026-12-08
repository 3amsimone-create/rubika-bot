import os
import time
import requests

TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("توکن تنظیم نشده است")

API = f"https://botapi.rubika.ir/v3/{TOKEN}/"

def send_message(chat_id, text):
    requests.post(
        API + "sendMessage",
        json={
            "chat_id": chat_id,
            "text": text
        },
        timeout=20
    )

offset = None

print("Rubika bot is running...")

while True:
    try:
        data = {"limit": 20}

        if offset:
            data["offset_id"] = offset

        response = requests.post(
            API + "getUpdates",
            json=data,
            timeout=30
        )

        result = response.json()
        info = result.get("data", {})

        if result.get("status") == "OK":

            for update in info.get("updates", []):

                if update.get("type") != "NewMessage":
                    continue

                msg = update.get("new_message", {})

                if msg.get("sender_type") != "User":
                    continue

                text = msg.get("text", "")
                chat_id = update.get("chat_id")

                if text and chat_id:
                    send_message(
                        chat_id,
                        "سلام! 👋 پیام شما دریافت شد. به‌زودی پاسخ می‌دهم."
                    )

            offset = info.get("next_offset_id", offset)

        time.sleep(5)

    except Exception as e:
        print("Error:", e)
        time.sleep(10)
