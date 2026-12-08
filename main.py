import os
import time
import requests

# تنظیمات ربات
TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("RUBIKA_TOKEN تنظیم نشده است!")

API = f"https://botapi.rubika.ir/v3/{TOKEN}/"


# ارسال درخواست به روبیکا
def api_request(method, data=None):
    response = requests.post(
        API + method,
        json=data or {},
        timeout=35
    )

    response.raise_for_status()
    return response.json()


# ارسال پیام
def send_message(chat_id, text):
    return api_request("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })


# شروع ربات
print("Sam Bot Started!")


offset = None

while True:
    try:

        data = {
            "limit": 20
        }

        if offset:
            data["offset_id"] = offset

        result = api_request("getUpdates", data)

        if result.get("status") == "OK":

            info = result.get("data", {})

            for update in info.get("updates", []):

                if update.get("type") != "NewMessage":
                    continue

                msg = update.get("new_message", {})

                if msg.get("sender_type") != "User":
                    continue

                text = msg.get("text", "")
                chat_id = update.get("chat_id")

                if not text or not chat_id:
                    continue

                user_text = text.strip().lower()

                # پاسخ به پیام‌ها

                if user_text == "/start":

                    reply = "سلام! به ربات سام خوش اومدی 🌹"

                elif "سلام" in user_text:

                    reply = "سلام! خوبی؟ 😊"

                elif "خوبی" in user_text:

                    reply = "ممنون، تو چطوری؟ 💗"

                elif "اسمت" in user_text:

                    reply = "من ربات اختصاصی سام هستم 🤖"

                elif "خداحافظ" in user_text:

                    reply = "فعلاً! مراقب خودت باش 👋"

                else:

                    reply = "پیامت رو دریافت کردم 💗"

                send_message(chat_id, reply)

            offset = info.get("next_offset_id", offset)

        time.sleep(5)

    except Exception as e:

        print("Error:", e)

        time.sleep(10)
