import requests
import time
import random
import os

# تنظیمات ربات
TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("RUBIKA_TOKEN is missing!")

API = f"https://botapi.rubika.ir/v3/{TOKEN}/"


# ارسال پیام
def send_message(chat_id, text):
    url = API + "sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": text
    }

    response = requests.post(
        url,
        json=payload,
        timeout=20
    )

    return response.json()


# پاسخ های هوشمند ربات
def get_reply(text):

    text = text.strip().lower()

    if text == "/start":
        return "سلام! 🌹 به ربات اختصاصی سام خوش اومدی!"

    elif text == "/help":
        return (
            "🤖 منوی ربات سام\n\n"
            "سلام - خوشامدگویی\n"
            "خوبی - احوالپرسی\n"
            "اسمت چیه - معرفی ربات\n"
            "ممنون - تشکر\n"
            "خداحافظ - خداحافظی\n"
            "/help - راهنما"
        )

    elif "سلام" in text or "درود" in text:
        return random.choice([
            "سلام! سام اومد 🌹",
            "درود به روی ماهت ❤️",
            "سلام رفیق! چه خبر؟ 🔥",
            "خوش اومدی! 😊"
        ])

    elif "خوبی" in text:
        return random.choice([
            "عالی‌ام! تو چطوری؟ 💗",
            "خوبم، تو خوبی؟ 😊",
            "همه چی روبراهه! 😎"
        ])

    elif "اسمت" in text:
        return "من ربات اختصاصی سام هستم 🤖"

    elif "ممنون" in text:
        return "قربون محبتت ❤️"

    elif "خداحافظ" in text:
        return "فعلاً! مراقب خودت باش 👋"

    elif "صبح بخیر" in text:
        return "صبح تو هم بخیر! ☀️"

    elif "شب بخیر" in text:
        return "شب قشنگی داشته باشی 🌙"

    elif "دوستت دارم" in text:
        return "چه محبت قشنگی! ❤️"

    elif "سام" in text:
        return "جانم؟ 😎"

    else:
        return random.choice([
            "جالبه! بیشتر بگو 😊",
            "خب خب! دارم گوش می‌دم 👀",
            "چه خبر؟ 🌹",
            "پیامت رو دریافت کردم ❤️",
            "بگو ببینم چی شده؟",
            "من اینجام! 🤖"
        ])


# شروع فعالیت ربات
def main():

    print("Sam Bot is running...")

    offset = None

    while True:

        try:

            payload = {
                "limit": 20
            }

            if offset is not None:
                payload["offset_id"] = offset

            response = requests.post(
                API + "getUpdates",
                json=payload,
                timeout=30
            )

            result = response.json()

            if result.get("status") == "OK":

                info = result.get("data", {})
                updates = info.get("updates", [])

                for update in updates:

                    msg = update.get("new_message", {})

                    if msg.get("sender_type") != "User":
                        continue

                    user_text = msg.get("text", "")
                    chat_id = update.get("chat_id")

                    if user_text and chat_id:

                        reply = get_reply(user_text)

                        send_message(chat_id, reply)

                        print(
                            "Message:",
                            user_text,
                            "Reply:",
                            reply
                        )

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
