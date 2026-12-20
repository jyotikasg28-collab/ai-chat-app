from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)

# 🔑 Put your Gemini API key
client = genai.Client(api_key="AIzaSyBYoW4kSRcVvCm-HzcUNYrojDcsCHyI3BE")

MODEL = "models/gemini-2.0-flash"

# ---------------------------
# 🧠 SMART OFFLINE AI
# ---------------------------
def offline_ai(message, mode):
    msg = message.lower()

    # Greeting
    if any(x in msg for x in ["hi", "hello", "hey"]):
        return "Hello 👋 How can I help you today?"

    # Conversation
    if "how are you" in msg:
        return "I'm doing great 😊 How can I help you?"

    # Personal care
    if any(x in msg for x in ["hair", "skin", "face", "pimple"]):
        return """It seems like a personal care question 👍
- Maintain healthy diet 🥗
- Drink water 💧
- Reduce stress 😌
- Follow proper routine

If problem continues, consult a doctor."""

    # General fallback (VERY IMPORTANT)
    if mode == "explain":
        return f"{message.capitalize()} is an interesting topic. Let me explain it in simple terms. It involves important concepts useful for learning and real life."

    elif mode == "summarize":
        return f"In short, {message} is an important topic with key ideas that are useful to understand."

    elif mode == "notes":
        return f"""📘 NOTES ON {message.upper()}
- Basic concept
- Important points
- Real-world usage
- Useful for exams"""

    else:
        return f"{message.capitalize()} is an interesting topic. I can explain, summarize, or give notes if you want 👍"


# ---------------------------
# 🌐 ROUTES
# ---------------------------
@app.route("/")
def home():
    return "🚀 Hybrid AI Running"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")
    mode = data.get("mode", "normal")

    # 🧠 System prompt for Gemini
    system_prompt = f"""
You are a helpful AI assistant like ChatGPT.

Mode: {mode}

If mode is explain → explain clearly
If summarize → give short summary
If notes → give bullet notes
Keep answers simple and useful.
"""

    try:
        # 🔥 Try real AI
        response = client.models.generate_content(
            model=MODEL,
            contents=system_prompt + "\nUser: " + message
        )

        reply = response.text

    except Exception as e:
    print("❌ GEMINI ERROR:", e)
    reply = offline_ai(message, mode)

    return jsonify({"reply": reply})


# ---------------------------
# 🚀 RUN SERVER
# ---------------------------
if __name__ == "__main__":
    print("🚀 Hybrid AI running on http://127.0.0.1:5000")
    app.run(debug=True)