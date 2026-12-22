import os
import uuid
from flask import Flask, render_template, request, jsonify, session
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-only-change-me")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = "You are a friendly study assistant for CS students."

# One chat object per visitor, stored by session id
chats = {}


def create_chat():
    return client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
        ),
    )

def get_chat():
    sid = session.get("sid")
    if not sid or sid not in chats:
        sid = str(uuid.uuid4())
        session["sid"] = sid
        chats[sid] = create_chat()
    return chats[sid]


@app.route("/")
def home():
    # Opening or refreshing the page starts a fresh conversation
    sid = session.pop("sid", None)
    if sid:
        chats.pop(sid, None)
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat_route():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400
    try:
        response = get_chat().send_message(user_message)
        return jsonify({"reply": response.text})
    except Exception as e:
        print("Error:", repr(e))
        return jsonify({"error": "Something went wrong. Try again."}), 500


if __name__ == "__main__":
    app.run(debug=True)