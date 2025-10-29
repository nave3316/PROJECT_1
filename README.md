# PolySpeak - Multilingual File Translator with Speech Output

A full-stack web application that extracts text from various file types (PDF, DOCX, TXT, images, audio), translates it into multiple languages, and generates speech output.

## Features

- **Multi-format Support**: PDF, DOCX, TXT, JPG/PNG images, MP3/WAV audio files
- **Text Extraction**: 
  - PDF using pdfminer.six
  - DOCX using python-docx
  - Images using Tesseract OCR
  - Audio using Speech Recognition
- **Translation**: 20+ languages supported using deep-translator
- **Speech Generation**: Text-to-speech using Google Text-to-Speech (gTTS)
- **Modern UI**: Clean, responsive interface built with React and Tailwind CSS

## Prerequisites

Before running the application, ensure you have the following installed:

- **Python 3.8+**
- **Node.js 16+**
- **Tesseract OCR** (for image text extraction)

### Installing Tesseract OCR

#### Windows
1. Download the installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer and note the installation path (usually `C:\Program Files\Tesseract-OCR`)
3. Add Tesseract to your system PATH or set the environment variable:
   ```bash
   setx TESSDATA_PREFIX "C:\Program Files\Tesseract-OCR\tessdata"
   ```

#### macOS
```bash
brew install tesseract
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install tesseract-ocr
```

## Installation & Setup

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the Flask server:
   ```bash
   python app.py
   ```

The backend will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## Usage

1. Open your browser and go to `http://localhost:5173`
2. Upload a file using the drag-and-drop area or click to select
3. Choose your target language from the dropdown
4. Click "Translate & Generate Speech"
5. View the extracted text, translated text, and play the generated audio

## Supported File Types

- **Documents**: PDF, DOCX, TXT
- **Images**: JPG, JPEG, PNG
- **Audio**: MP3, WAV

## Supported Languages

- English, Tamil, Hindi, Spanish, French, German
- Italian, Portuguese, Russian, Japanese, Korean, Chinese
- Arabic, Bengali, Telugu, Marathi, Gujarati, Kannada
- Malayalam, Punjabi, Urdu

## API Endpoints

- `POST /upload` - Upload file and get translation
- `GET /audio/<filename>` - Download generated audio
- `GET /languages` - Get list of supported languages
- `GET /health` - Health check

## Project Structure

```
pp 1/
├── frontend/                 # React frontend
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── package.json
│   └── tailwind.config.js
├── backend/                 # Flask backend
│   ├── app.py             # Main Flask application
│   ├── requirements.txt   # Python dependencies
│   ├── uploads/           # Temporary file storage
│   └── audio_output/      # Generated audio files
└── README.md
```

## Deployment

### Backend (Render/Railway)

1. Create a new web service
2. Connect your GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python app.py`
5. Add environment variables if needed

### Frontend (Vercel/Netlify)

1. Connect your GitHub repository
2. Set build command: `npm run build`
3. Set output directory: `dist`
4. Deploy

## Troubleshooting

### Common Issues

1. **Tesseract not found**: Ensure Tesseract is installed and in your PATH
2. **Audio generation fails**: Check internet connection (gTTS requires internet)
3. **File upload fails**: Ensure file size is under 10MB
4. **CORS errors**: Make sure backend is running on port 5000

### Error Messages

- "Error extracting text from image": Tesseract OCR not properly installed
- "Error generating speech": Check internet connection and language support
- "Unsupported file type": File format not supported
- "File size must be less than 10MB": File too large

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- [pdfminer.six](https://github.com/pdfminer/pdfminer.six) for PDF text extraction
- [python-docx](https://python-docx.readthedocs.io/) for DOCX processing
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) for image text extraction
- [deep-translator](https://github.com/nidhaloff/deep-translator) for translation
- [gTTS](https://github.com/pndurette/gTTS) for text-to-speech
- [React](https://reactjs.org/) and [Tailwind CSS](https://tailwindcss.com/) for the frontend
