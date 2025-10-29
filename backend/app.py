import os
import tempfile
import uuid
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import pdfminer
from pdfminer.high_level import extract_text
from docx import Document
import pytesseract
from PIL import Image
import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import io
import base64

app = Flask(__name__)
CORS(app)

# Create directories for temporary files
UPLOAD_FOLDER = 'uploads'
AUDIO_FOLDER = 'audio_output'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

# Language mapping for translation and TTS
LANGUAGE_MAP = {
    'english': 'en',
    'tamil': 'ta',
    'hindi': 'hi',
    'spanish': 'es',
    'french': 'fr',
    'german': 'de',
    'italian': 'it',
    'portuguese': 'pt',
    'russian': 'ru',
    'japanese': 'ja',
    'korean': 'ko',
    'chinese': 'zh',
    'arabic': 'ar',
    'bengali': 'bn',
    'telugu': 'te',
    'marathi': 'mr',
    'gujarati': 'gu',
    'kannada': 'kn',
    'malayalam': 'ml',
    'punjabi': 'pa',
    'urdu': 'ur'
}

def extract_from_pdf(file_path):
    """Extract text from PDF file"""
    try:
        text = extract_text(file_path)
        return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")

def extract_from_docx(file_path):
    """Extract text from DOCX file"""
    try:
        doc = Document(file_path)
        text = []
        for paragraph in doc.paragraphs:
            text.append(paragraph.text)
        return '\n'.join(text).strip()
    except Exception as e:
        raise Exception(f"Error extracting text from DOCX: {str(e)}")

def extract_from_image(file_path):
    """Extract text from image using OCR"""
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from image: {str(e)}")

def extract_from_audio(file_path):
    """Extract text from audio file using speech recognition"""
    try:
        recognizer = sr.Recognizer()
        with sr.AudioFile(file_path) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
            return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from audio: {str(e)}")

def translate_text(text, target_language):
    """Translate text to target language"""
    try:
        if not text.strip():
            return ""
        
        # Get language code
        lang_code = LANGUAGE_MAP.get(target_language.lower(), 'en')
        
        # Translate text
        translator = GoogleTranslator(source='auto', target=lang_code)
        translated_text = translator.translate(text)
        return translated_text
    except Exception as e:
        raise Exception(f"Error translating text: {str(e)}")

def text_to_speech(text, target_language):
    """Convert text to speech and return audio file path"""
    try:
        if not text.strip():
            return None
            
        # Get language code
        lang_code = LANGUAGE_MAP.get(target_language.lower(), 'en')
        
        # Generate unique filename
        audio_filename = f"speech_{uuid.uuid4().hex}.mp3"
        audio_path = os.path.join(AUDIO_FOLDER, audio_filename)
        
        # Generate speech
        tts = gTTS(text=text, lang=lang_code, slow=False)
        tts.save(audio_path)
        
        return audio_filename
    except Exception as e:
        raise Exception(f"Error generating speech: {str(e)}")

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        target_language = request.form.get('language', 'english')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate file type
        allowed_extensions = {'.pdf', '.docx', '.txt', '.jpg', '.jpeg', '.png', '.mp3', '.wav'}
        file_ext = os.path.splitext(file.filename)[1].lower()
        
        if file_ext not in allowed_extensions:
            return jsonify({'error': 'Unsupported file type'}), 400
        
        # Save uploaded file temporarily
        filename = f"{uuid.uuid4().hex}{file_ext}"
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        # Extract text based on file type
        extracted_text = ""
        
        if file_ext == '.pdf':
            extracted_text = extract_from_pdf(file_path)
        elif file_ext == '.docx':
            extracted_text = extract_from_docx(file_path)
        elif file_ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                extracted_text = f.read()
        elif file_ext in ['.jpg', '.jpeg', '.png']:
            extracted_text = extract_from_image(file_path)
        elif file_ext in ['.mp3', '.wav']:
            extracted_text = extract_from_audio(file_path)
        
        # Translate text
        translated_text = translate_text(extracted_text, target_language)
        
        # Generate speech
        audio_filename = text_to_speech(translated_text, target_language)
        
        # Clean up uploaded file
        os.remove(file_path)
        
        response_data = {
            'success': True,
            'extracted_text': extracted_text,
            'translated_text': translated_text,
            'audio_file': audio_filename
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        # Clean up file if it exists
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
        
        return jsonify({'error': str(e)}), 500

@app.route('/audio/<filename>')
def get_audio(filename):
    """Serve generated audio files"""
    try:
        audio_path = os.path.join(AUDIO_FOLDER, filename)
        if os.path.exists(audio_path):
            return send_file(audio_path, as_attachment=False, mimetype='audio/mpeg')
        else:
            return jsonify({'error': 'Audio file not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/languages', methods=['GET'])
def get_languages():
    """Get list of supported languages"""
    return jsonify({
        'languages': list(LANGUAGE_MAP.keys())
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
