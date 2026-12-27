import json
import os
from datetime import datetime, timezone

from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN")


# Meta llama a esta ruta (GET) cuando das clic en "Verificar y guardar"
@app.get("/")
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge", "")

    if VERIFY_TOKEN and mode == "subscribe" and token == VERIFY_TOKEN:
        print("WEBHOOK VERIFIED", flush=True)
        return challenge, 200, {"Content-Type": "text/plain"}
    return "", 403


# Meta manda aquí (POST) los mensajes y estados
@app.post("/")
def receive():
    data = request.get_json(silent=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n\nWebhook received {timestamp} UTC\n", flush=True)
    print(json.dumps(data, indent=2, ensure_ascii=False), flush=True)
    return "", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 3000)))