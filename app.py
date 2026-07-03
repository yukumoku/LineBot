from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/')
def index():
    return "Hello, LineBot!"

@app.route("/callback", methods=["POST"])
def callback():
    data = request.json

    for event in data["events"]:
        text = event["message"]["text"]
        print(f"受信: {text}")

    
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True)