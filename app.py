from flask import Flask, render_template, request, jsonify
from google import genai
from gtts import gTTS
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    topic = data.get('topic', 'SDMSMK College')
    lang = data.get('language', 'Telugu')

    # Prompt for Deepika & Sruthi 2-person talk
    prompt = f"""
    Write a 2-minute podcast conversation in {lang} between two SDMSMK College friends: Deepika and Sruthi.
    Topic: {topic}
    
    Rules:
    1. Format must be: Deepika: ...  Sruthi: ...
    2. Make it fun, natural, about college events, studies, canteen, fests.
    3. Keep it 250-300 words. Start with Hi and end with Bye.
    4. Use simple college student language.
    """

    # Generate Script
    response = client.models.generate_content(
        model="gemini-1.5-flash-8b", 
        contents=prompt
    )
    script = response.text

    # Convert to Voice - FREE
    tts_lang = 'te' if lang == 'Telugu' else 'en'
    tts = gTTS(text=script, lang=tts_lang, slow=False)
    
    # Save audio in static folder so browser can play it
    audio_file_path = os.path.join('static', 'podcast.mp3')
    tts.save(audio_file_path)

    return jsonify({"script": script, "audio_url": "/static/podcast.mp3"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)