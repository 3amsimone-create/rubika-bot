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
                      user_text = text.strip().lower()

                      if user_text == "/start":
                        reply = "سلام! به ربات سام خوش اومدی 🌹"

                      elif "سلام" in user_text:
                          reply = "سلام! خوبی؟ 😊"

                      elif "خوبی" in user_text:
                          reply = "ممنون، تو چطوری؟ ❤️"

                      elif "اسمت" in user_text:
                          reply = "من ربات اختصاصی سام هستم 🤖"

                      elif "خداحافظ" in user_text:
                          reply = "فعلاً! مراقب خودت باش 👋"

                      else:
                          reply = "پیامت رو دریافت کردم ❤️"

                     send_message(chat_id, reply)

            offset = info.get("next_offset_id", offset)

        time.sleep(5)

    except Exception as e:
        print("Error:", e)
        time.sleep(10)
