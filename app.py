import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def reply_to_line(reply_token, message):
    url = "https://api.line.me/v2/bot/message/reply"

    headers = {
        "Authorization": f"Bearer {LINE_CHANNEL_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    body = {
        "replyToken": reply_token,
        "messages": [
            {
                "type": "text",
                "text": message
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=body
    )

    print(response.status_code)
    print(response.text)

@app.route('/')
def index():
    return "Hello, LineBot!"

@app.route("/callback", methods=["POST"])
def callback():
    data = request.json
    print(data)

    if not data or "events" not in data:
        return jsonify({"status": "ok"})

    for event in data["events"]:
        print(event)

    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True)