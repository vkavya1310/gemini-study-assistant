import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key="GEMINI_API_KEY")
chat = client.chats.create(model="gemini-3.5-flash-lite")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        break
    response = chat.send_message(user_input)
    print("Bot:", response.text)