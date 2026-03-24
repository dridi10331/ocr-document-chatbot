"""
OCR Chatbot - Streamlit App
Upload images/PDFs, extract text, and chat about the content
"""

import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image
import tempfile

# Load environment
load_dotenv()

# Import modules
from ocr_engine import OCREngine
from chatbot_ocr import OCRChatbot

# Page config
st.set_page_config(
    page_title="OCR Chatbot",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .ocr-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 20%;
    }
    .assistant-message {
        background-color: #f8f9fa;
        border-left: 4px solid #667eea;
        margin-right: 20%;
    }
</style>
""", unsafe_allow_html=True)

# Check API key
if not os.getenv("GROQ_API_KEY"):
    st.error("⚠️ GROQ_API_KEY not found in .env file!")
    st.stop()

# Initialize session state
if "ocr_engine" not in st.session_state:
    st.session_state.ocr_engine = OCREngine(language="eng")

if "chatbot" not in st.session_state:
    st.session_state.chatbot = OCRChatbot()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "extracted_text" not in st.session_state:
    st.session_state.extracted_text = None

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    
    # OCR Language
    st.markdown("### 🌍 OCR Language")
    available_langs = {
        "eng": "English",
        "fra": "French",
        "ara": "Arabic",
        "spa": "Spanish",
        "deu": "German"
    }
    
    selected_lang = st.selectbox(
        "Select language:",
        options=list(available_langs.keys()),
        format_func=lambda x: available_langs[x]
    )
    
    if selected_lang != st.session_state.ocr_engine.language:
        st.session_state.ocr_engine.language = selected_lang
    
    st.markdown("---")
    
    # File Upload
    st.markdown("### 📤 Upload Document")
    uploaded_file = st.file_uploader(
        "Choose an image or PDF",
        type=["png", "jpg", "jpeg", "pdf"],
        help="Upload an image or PDF to extract text"
    )
    
    if uploaded_file:
        with st.spinner("🔍 Extracting text..."):
            # Save temp file
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name
            
            # Extract text
            result = st.session_state.ocr_engine.extract_from_file(tmp_path)
            
            # Clean up
            os.unlink(tmp_path)
            
            if result["success"]:
                st.session_state.extracted_text = result["text"]
                st.session_state.chatbot.set_extracted_text(result["text"], result)
                st.success(f"✅ Extracted {result['word_count']} words (Confidence: {result['confidence']:.1f}%)")
            else:
                st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
    
    st.markdown("---")
    
    # Stats
    st.markdown("### 📊 Statistics")
    if st.session_state.extracted_text:
        stats = st.session_state.chatbot.get_stats()
        st.metric("Words Extracted", stats["document_length"])
        st.metric("Messages", stats["total_messages"])
        st.metric("OCR Confidence", f"{stats['ocr_confidence']:.1f}%")
    else:
        st.info("Upload a document to see stats")
    
    st.markdown("---")
    
    # Actions
    st.markdown("### 🔧 Actions")
    
    if st.button("🔄 Auto-Analyze", use_container_width=True, disabled=not st.session_state.extracted_text):
        with st.spinner("Analyzing..."):
            analysis = st.session_state.chatbot.analyze_document()
            st.session_state.messages.append({
                "role": "assistant",
                "content": analysis
            })
            st.rerun()
    
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chatbot.clear_history()
        st.session_state.messages = []
        st.rerun()
    
    if st.button("📄 Clear Document", use_container_width=True):
        st.session_state.chatbot.clear_document()
        st.session_state.extracted_text = None
        st.session_state.messages = []
        st.rerun()

# Main content
st.markdown('<h1 class="main-header">📄 OCR Chatbot</h1>', unsafe_allow_html=True)

# Show extracted text
if st.session_state.extracted_text:
    with st.expander("📝 Extracted Text", expanded=False):
        st.text_area(
            "OCR Result",
            value=st.session_state.extracted_text,
            height=200,
            label_visibility="collapsed"
        )
else:
    st.info("👈 Upload an image or PDF in the sidebar to get started!")

# Chat interface
st.markdown("### 💬 Chat with Your Document")

# Display messages
for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    
    if role == "user":
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>👤 You:</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message assistant-message">
            <strong>🤖 Assistant:</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)

# Chat input
if st.session_state.extracted_text:
    user_input = st.chat_input("Ask about the document...")
    
    if user_input:
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Get response
        with st.spinner("🤔 Thinking..."):
            response = st.session_state.chatbot.chat(user_input)
        
        # Add assistant message
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
        
        st.rerun()
else:
    st.chat_input("Upload a document first...", disabled=True)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888;'>Built with Tesseract OCR, LangChain & Streamlit | Powered by Groq</p>",
    unsafe_allow_html=True
)
