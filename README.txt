Gemini Chatbot
A simple web chatbot built with Python (Flask) and the Google Gemini API, with a plain HTML / CSS / JavaScript frontend. Each visitor gets their own conversation, and the bot can use Google Search grounding for up-to-date or obscure topics.


 Features:
Chat interface with user and bot message bubbles
Flask backend that keeps the API key on the server
Separate chat history for each visitor (Flask sessions)
System instruction to give the bot a role (study assistant for CS students)
Optional Google Search grounding for current or niche information
Error handling for empty messages and failed API requests

Tech Stack:
Backend: Python, Flask
AI: Google Gemini API (
google-genai SDK)
Frontend: HTML, CSS, JavaScript (fetch API)
Config: python-dotenv

Project Structure

gemini-chatbot/
├
── app.py
├
── requirements.txt
├
── .env.example
├
── .gitignore
├
── templates/
│   └── index.html
└── static/
├
── style.css
└── script.js


Setup
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        
source venv/bin/activate     
# Windows
# Mac/Linux

3. Install dependencies
python -m pip install -r requirements.txt

4. Add your keys. Copy 
.env.example to 
.env and fill it in:
GEMINI_API_KEY=your_gemini_api_key_here
FLASK_SECRET_KEY=your_random_secret_here
Get a Gemini API key at 
Google AI Studio.
Generate a secret key with:
python -c "import secrets; print(secrets.token_hex(16))"

5. Run the app

python app.py
Then open 
http://127.0.0.1:5000 in your browser.

How It Works
1. The browser sends your message to the Flask /chat endpoint using fetch.
2. Flask finds the visitor's chat session and sends the message to Gemini.
3. Gemini's reply is returned as JSON and shown in the chat window.

Limitations
Chat history is stored in server memory, so it is lost when the server restarts.
No login, database or rate limiting, so it is meant for local use and learning.
The free Gemini tier has rate limits and quotas; you may see 429 errors.
Like any LLM, the bot can give incorrect answers, so verify important information.

Roadmap
Markdown rendering for replies (code blocks, lists)
Streaming responses
Save chat history in a database (SQLite)
RAG: answer questions from my own notes and PDFs
Deploy online

Security Note
Never commit your .env file  It is listed in .gitignore .

License
MIT

.gitignore .