from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/')
def index():
    return "Hello, LineBot!"

@app.route("/callback", methods=["POST"])
def callback():
    data = request.json

    print("LINEから受け取ったデータ:")
    print(data)

    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True)