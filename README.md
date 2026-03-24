# 📄 OCR Chatbot

An intelligent chatbot that extracts text from images and PDFs using OCR (Optical Character Recognition) and allows you to chat about the content using AI.

## 🎯 Features

- **Multi-format Support**: Upload images (PNG, JPG, JPEG) or PDF documents
- **Advanced OCR**: Powered by Tesseract with image preprocessing for better accuracy
- **Multi-language**: Support for English, French, Arabic, Spanish, and German
- **AI Chat**: Conversational interface to analyze and discuss document content
- **Auto-Analysis**: Automatic document type detection and content summary
- **Real-time Stats**: Track OCR confidence, word count, and conversation metrics
- **Clean UI**: Modern Streamlit interface with gradient styling

## 🛠️ Technologies

- **Tesseract OCR**: Text extraction engine
- **LangChain**: AI conversation framework
- **Groq**: Fast LLM inference (Llama 3.1)
- **Streamlit**: Web interface
- **OpenCV**: Image preprocessing
- **pdf2image**: PDF to image conversion

## 📋 Prerequisites

### 1. Install Tesseract OCR

**Windows:**
```bash
# Download installer from:
https://github.com/UB-Mannheim/tesseract/wiki

# Install to default location:
C:\Program Files\Tesseract-OCR\
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-fra  # For French
sudo apt-get install tesseract-ocr-ara  # For Arabic
```

**macOS:**
```bash
brew install tesseract
brew install tesseract-lang  # For additional languages
```

### 2. Install Poppler (for PDF support)

**Windows:**
```bash
# Download from:
https://github.com/oschwartz10612/poppler-windows/releases/

# Add to PATH or extract to project folder
```

**Linux:**
```bash
sudo apt-get install poppler-utils
```

**macOS:**
```bash
brew install poppler
```

## 🚀 Installation

1. Clone or navigate to the project directory:
```bash
cd "chatbot avec ocr"
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
# Copy example file
cp .env.example .env

# Edit .env and add your Groq API key
GROQ_API_KEY=your_api_key_here
```

## 🔑 Get Groq API Key

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create new API key
5. Copy and paste into `.env` file

## 💻 Usage

### Start the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Using the Chatbot

1. **Select Language**: Choose OCR language from sidebar (English, French, Arabic, etc.)
2. **Upload Document**: Click "Browse files" and select an image or PDF
3. **Wait for Extraction**: OCR will process and extract text automatically
4. **View Extracted Text**: Expand the "Extracted Text" section to see results
5. **Chat**: Ask questions about the document in the chat input
6. **Auto-Analyze**: Click "Auto-Analyze" for automatic document analysis

### Example Questions

- "What type of document is this?"
- "Summarize the main points"
- "Extract all dates and amounts"
- "Translate this to English"
- "What is the total amount?"
- "Who is the sender?"

## 📁 Project Structure

```
chatbot avec ocr/
├── app.py                 # Streamlit UI
├── ocr_engine.py          # OCR extraction logic
├── chatbot_ocr.py         # LangChain chatbot
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (not in git)
├── .env.example           # Example environment file
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🔧 Configuration

### OCR Settings

Edit `ocr_engine.py` to adjust Tesseract path:
```python
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### Chatbot Settings

Modify `chatbot_ocr.py` to change model or temperature:
```python
OCRChatbot(
    model_name="llama-3.1-8b-instant",  # Groq model
    temperature=0.7                      # Creativity (0-1)
)
```

## 🎨 Features Explained

### Image Preprocessing

The OCR engine applies several preprocessing steps:
- Grayscale conversion
- Otsu's thresholding
- Noise reduction
- Contrast enhancement

This improves OCR accuracy, especially for low-quality images.

### Conversation Memory

The chatbot maintains conversation history, allowing contextual follow-up questions about the document.

### Multi-page PDF Support

PDFs are converted to images page-by-page, with text extracted from each page and combined into a single document.

## 🐛 Troubleshooting

### Tesseract Not Found
```
Error: Tesseract is not installed or not in PATH
```
**Solution**: Install Tesseract and verify path in `ocr_engine.py`

### PDF Conversion Error
```
Error: Unable to convert PDF to images
```
**Solution**: Install Poppler and add to system PATH

### Low OCR Accuracy
**Solutions**:
- Use higher resolution images
- Ensure good lighting and contrast
- Select correct language in sidebar
- Try preprocessing the image externally

### API Key Error
```
Error: GROQ_API_KEY not found
```
**Solution**: Create `.env` file with valid Groq API key

## 📊 Performance Tips

- Use images with at least 300 DPI for best results
- Crop images to remove unnecessary borders
- Ensure text is horizontal (not rotated)
- Use high contrast between text and background
- For PDFs, limit to 10-20 pages for faster processing

## 🔒 Security

- Never commit `.env` file to version control
- Keep your Groq API key private
- Regenerate API key if accidentally exposed
- Use `.gitignore` to exclude sensitive files

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this project.

## 📧 Support

For issues or questions, refer to:
- [Tesseract Documentation](https://tesseract-ocr.github.io/)
- [LangChain Docs](https://python.langchain.com/)
- [Groq API Docs](https://console.groq.com/docs)
- [Streamlit Docs](https://docs.streamlit.io/)

---

Built with ❤️ using Tesseract OCR, LangChain & Streamlit | Powered by Groq
