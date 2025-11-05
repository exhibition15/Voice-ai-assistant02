from flask import Flask, request, send_file
import google.generativeai as genai
from gtts import gTTS
import time
import os

app = Flask(__name__)

# Yaha apni Gemini API Key daalo
genai.configure(api_key="AIzaSyDWR7SSQxVXPr6_c_78CymdSP4yQyiTzRs")

model = genai.GenerativeModel("gemini-pro")

@app.route("/talk", methods=["POST"])
def talk():
    data = request.json
    user_text = data["message"]

    response = model.generate_content(user_text)
    reply_text = response.text

    filename = f"voice_{int(time.time())}.mp3"
    tts = gTTS(reply_text, lang="en")
    tts.save(filename)

    return {"reply": reply_text, "voice": filename}

@app.route("/get_voice/<filename>")
def get_voice(filename):
    return send_file(filename)

app.run(host="0.0.0.0", port=5000)