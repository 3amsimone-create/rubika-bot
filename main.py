import os
import time
import requests
import random

# تنظیمات ربات
TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("توکن ربات تنظیم نشده است!")

API = f"https://botapi.rubika.ir/v3/{TOKEN}/"


# ارسال درخواست به روبیکا
def api_request(method, data=None):
    response = requests.post(
        API + method,
        json=data or {},
        timeout=35
    )
    return response.json()


# ارسال پیام
def send_message(chat_id, text):
    api_request("sendMessage", {
        "chat_id": chat_id,
        "text": text
    })


# پاسخ هوشمند ربات
def get_reply(text):

    text = text.strip().lower()

    if text == "/start":
        return "سلام! 🌹 به ربات سام خوش اومدی!"

    elif text == "/help":
        return "🤖 دستورات ربات سام:\nسلام\nخوبی\nاسمت چیه\nخداحافظ"

    elif "سلام" in text:
        return "سلام! خوبی؟ 😊"

    elif "خوبی" in text:
        return "ممنون، تو چطوری؟ 💗"

    elif "اسمت" in text:
        return "🤖 من ربات اختصاصی سام هستم!"

    elif "خداحافظ" in text:
        return "فعلاً! مراقب خودت باش 👋"

    elif "درود" in text:
        return "درود بر تو! 🌹 خوش اومدی"

    elif "ممنون" in text:
        return "قربون محبتت ❤️"

    elif "صبح بخیر" in text:
        return "صبح تو هم بخیر! ☀️"

    elif "شب بخیر" in text:
        return "شب تو هم بخیر! 🌙"

    elif "دوستت دارم" in text:
        return "چه محبت قشنگی! ❤️"

    elif "ربات" in text:
        return "🤖 من ربات اختصاصی سام هستم!"

    else:
        return random.choice([
            "جالبه! 😊 بیشتر بگو",
            "پیامت رو دریافت کردم 💗",
            "چه خبر؟ 🌹",
            "دارم گوش می‌دم 👀",
            "بگو ببینم چی شده؟"
        ])


# شروع فعالیت ربات
def main():

    offset = None

    print("Sam Bot is running...")

    while True:

        try:

            data = {}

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

                    user_text = msg.get("text", "")
                    chat_id = update.get("chat_id")

                    if user_text and chat_id:

                        reply = get_reply(user_text)

                        send_message(chat_id, reply)

                offset = info.get(
                    "next_offset_id",
                    offset
                )

            else:
                print("Rubika API:", result)

            time.sleep(3)

        except Exception as e:

            print("Error:", e)

            time.sleep(10)


if __name__ == "__main__":
    main()
