"""
OCR Chatbot Module
Combines OCR with conversational AI
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from typing import List, Dict, Optional
from datetime import datetime


class OCRChatbot:
    """
    Chatbot that can analyze OCR-extracted text
    """
    
    def __init__(
        self,
        model_name: str = "llama-3.1-8b-instant",
        temperature: float = 0.7
    ):
        """
        Initialize OCR chatbot
        
        Args:
            model_name: Groq model name
            temperature: Response creativity
        """
        self.llm = ChatGroq(
            model=model_name,
            temperature=temperature
        )
        
        self.conversation_history: List[Dict] = []
        self.extracted_text: Optional[str] = None
        self.ocr_metadata: Optional[Dict] = None
        
        self._create_chain()
    
    def _create_chain(self):
        """Create LangChain chain"""
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an intelligent OCR assistant. You help users understand and analyze text extracted from images and documents.

Your capabilities:
- Analyze extracted text content
- Answer questions about the document
- Summarize information
- Extract specific data
- Translate or explain content
- Identify document type

When the user uploads a document, you'll receive the extracted text. Help them understand and work with this content.

Current extracted text:
{extracted_text}

Be helpful, accurate, and concise."""),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])
        
        self.chain = self.prompt | self.llm | StrOutputParser()
    
    def set_extracted_text(self, text: str, metadata: Dict):
        """
        Set the extracted text from OCR
        
        Args:
            text: Extracted text
            metadata: OCR metadata
        """
        self.extracted_text = text
        self.ocr_metadata = metadata
    
    def chat(self, user_input: str) -> str:
        """
        Chat with the bot about the extracted text
        
        Args:
            user_input: User's message
            
        Returns:
            Bot's response
        """
        # Convert history
        history_messages = []
        for msg in self.conversation_history:
            if msg["role"] == "user":
                history_messages.append(HumanMessage(content=msg["content"]))
            else:
                history_messages.append(AIMessage(content=msg["content"]))
        
        # Get response
        response = self.chain.invoke({
            "input": user_input,
            "history": history_messages,
            "extracted_text": self.extracted_text or "No document uploaded yet."
        })
        
        # Update history
        self.conversation_history.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().isoformat()
        })
        self.conversation_history.append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now().isoformat()
        })
        
        return response
    
    def analyze_document(self) -> str:
        """
        Automatically analyze the extracted document
        
        Returns:
            Analysis summary
        """
        if not self.extracted_text:
            return "No document has been uploaded yet."
        
        analysis_prompt = """Analyze this document and provide:
1. Document type (invoice, receipt, letter, etc.)
2. Key information extracted
3. Summary of content
4. Any notable details

Be concise and structured."""
        
        return self.chat(analysis_prompt)
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def clear_document(self):
        """Clear extracted document"""
        self.extracted_text = None
        self.ocr_metadata = None
        self.conversation_history = []
    
    def get_stats(self) -> Dict:
        """Get conversation statistics"""
        return {
            "total_messages": len(self.conversation_history),
            "has_document": self.extracted_text is not None,
            "document_length": len(self.extracted_text) if self.extracted_text else 0,
            "ocr_confidence": self.ocr_metadata.get("confidence", 0) if self.ocr_metadata else 0
        }
