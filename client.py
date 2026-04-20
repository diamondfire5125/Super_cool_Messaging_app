import requests

Base_URL = "https://stapling-nibble-reissue.ngrok-free.dev"

while True:
    user_input = input()
    if user_input == "/read":
        inbox = requests.get(f"{Base_URL}/messages")
        for i in inbox.json():
            print(i)
    else:
        requests.post(f"{Base_URL}/send", json={"content":user_input, "sender": "me", "recipient": "them"})

