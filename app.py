import os
import time
from flask import Flask, jsonify, request

app = Flask(__name__)

VERSION = os.environ.get("APP_VERSION", "dev")
DATA_DIR = os.environ.get("DATA_DIR", "./data")
NOTES_FILE = os.path.join(DATA_DIR, "notes.txt")
START = time.time()


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION, uptime_seconds=int(time.time() - START))


@app.get("/notes")
def list_notes():
    if not os.path.exists(NOTES_FILE):
        return jsonify(notes=[])
    with open(NOTES_FILE) as f:
        return jsonify(notes=[line.rstrip("\n") for line in f])


@app.post("/notes")
def add_note():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text:
        return jsonify(error="text is required"), 400
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(NOTES_FILE, "a") as f:
        f.write(text.replace("\n", " ") + "\n")
    return jsonify(saved=text), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
