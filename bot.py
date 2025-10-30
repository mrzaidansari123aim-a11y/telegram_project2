import requests

BOT_TOKEN = "8241041357:AAEEdDxIkFhtZ_K8A9vt9biK8z6zUZR0yFc"
CHAT_ID = "6154634063"

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, json={"chat_id": CHAT_ID, "text": msg})
    print("Status:", r.status_code, "Response:", r.text)

if __name__ == "__main__":
    send("Hello Zaid 👋 test message from your bot!")

import requests
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = "8241041357:AAEEdDxIkFhtZ_K8A9vt9biK8z6zUZR0yFc"
CHAT_ID   = "6154634063"

@app.route('/')
def home():
    return "Bot is running ✅"

@app.route('/alert', methods=['POST'])
def alert():
    data = request.json
    message = data.get('message', 'No message received')
    send_telegram_message(message)
    return {'status': 'ok'}, 200

@app.route('/start', methods=['GET'])
def start():
    send_telegram_message("Bot is active and ready ✅")
    return {'status': 'sent'}, 200

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, json=payload)

if __name__ == '__main__':
    app.run(port=5000)
