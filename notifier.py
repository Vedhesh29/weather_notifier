import requests
from dotenv import load_dotenv
import os
from weather import get_morning_weather, give_periods

load_dotenv()

telegram_token = os.getenv("TELEGRAM_TOKEN")
telegram_id = os.getenv("TELEGRAM_ID")

periods = give_periods()


MESSAGE = get_morning_weather(periods)

url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"

payload = {
    "chat_id": telegram_id,
    "text": MESSAGE
}

response = requests.post(url, data=payload)

if response.ok:
    print("Message sent!")
else:
    print("Failed:", response.text)