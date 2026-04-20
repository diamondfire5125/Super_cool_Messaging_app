from flask import Flask, request, jsonify
from database import init_db, save_message, get_messages
from encryption import encrypt_message, decrypt_message

app = Flask(__name__)

init_db()

@app.route("/send", methods=["POST"])
def send():
    data = request.json
    message = data["content"]
    save_message(data["sender"],data["recipient"],encrypt_message(message).decode())
    return jsonify({"status": "ok"})


@app.route("/messages", methods=["GET"])
def messages():
    messages= []
    for row in get_messages():
        str_message = row[3].encode()
        messages.append(decrypt_message(str_message))

    return jsonify (messages)

if __name__ == "__main__":
    app.run(debug=True)