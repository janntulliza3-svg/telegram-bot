import time
import requests
from bs4 import BeautifulSoup
import telebot

# ▶️ এখানে নিজের নতুন টোকেন বসাও
BOT_TOKEN = "8547711611:AAE1XJ5NZMZzegX9JfhIxgPXzVyype7WGYI"

# ▶️ যেসব Channel / Group এ পোস্ট যাবে — ID বসাও
# (Bot কে অবশ্যই Admin করতে হবে)
TARGETS = [
    --1002751726207
      -1003453946340
]

SITE_URL = "https://moviemagic.free.nf"
LAST_FILE = "last.txt"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")


def get_last_post():
    try:
        with open(LAST_FILE, "r") as f:
            return f.read().strip()
    except:
        return ""


def save_last_post(link):
    with open(LAST_FILE, "w") as f:
        f.write(link)


def check_site():
    html = requests.get(SITE_URL, timeout=25).text
    soup = BeautifulSoup(html, "html.parser")

    # প্রথম article পোস্ট নেয়
    post = soup.find("article")
    a = post.find("a")

    title = a.text.strip()
    link = a["href"]

    # একই পোস্ট আবার না যায়
    if link == get_last_post():
        return

    save_last_post(link)

    text = f"🎬 <b>{title}</b>\n\nকিভাবে ভিডিও দেখবেন 👇\n{link}"

    for chat in TARGETS:
        bot.send_message(chat, text)


def main():
    while True:
        try:
            check_site()
        except Exception as e:
            print("Error:", e)

        # প্রতি ১ মিনিটে চেক করবে
        time.sleep(60)


if __name__ == "__main__":
    main()

