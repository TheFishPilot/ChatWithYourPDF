import os
import logging
import streamlit as st
from dotenv import load_dotenv
import numpy as np
import tempfile
from io import BytesIO

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DemoRAGSystem:
    """Demo RAG system with mock responses"""
    
    def __init__(self):
        self.documents = []
        self.processed_files = []
        
    def extract_text_from_pdf(self, pdf_bytes):
        """Mock PDF processing"""
        # For demo, return sample text
        sample_text = """
        INTRODUCTION TO ARTIFICIAL INTELLIGENCE
        
        Artificial Intelligence (AI) is a branch of computer science that aims to create intelligent machines 
        that can perform tasks that typically require human intelligence. The field was founded in 1956 
        at the Dartmouth Workshop, where the term "Artificial Intelligence" was first coined.
        
        KEY CONCEPTS:
        
        1. Machine Learning: Algorithms that improve through experience
        2. Neural Networks: Computing systems inspired by biological neural networks
        3. Natural Language Processing: Understanding and generating human language
        4. Computer Vision: Analyzing and interpreting visual information
        5. Robotics: Designing intelligent machines that interact with the physical world
        
        APPLICATIONS:
        
        AI is used in various fields including healthcare, finance, transportation, and entertainment. 
        Common applications include virtual assistants, recommendation systems, autonomous vehicles, 
        and medical diagnosis tools.
        
        FUTURE OUTLOOK:
        
        The future of AI looks promising with continued advancements in deep learning, 
        quantum computing integration, and more sophisticated AI systems that can 
        solve increasingly complex problems.
        """
        
        return sample_text
    
    def split_text_into_chunks(self, text, chunk_size=1000, overlap=100):
        """Split text into manageable chunks"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        
        return chunks
    
    def process_pdf(self, pdf_bytes):
        """Process uploaded PDF"""
        self.documents = self.split_text_into_chunks(
            self.extract_text_from_pdf(pdf_bytes)
        )
        return True
    
    def query(self, question):
        """Demo query responses"""
        if not self.documents:
            return "Please upload and process a PDF document first."
        
        question_lower = question.lower()
        
        # Demo keyword-based responses
        if any(keyword in question_lower for keyword in [
            'what is ai', 'artificial intelligence', 'define ai'
        ]):
            return """Artificial Intelligence (AI) is a branch of computer science that aims to create intelligent machines that can perform tasks that typically require human intelligence. The field was founded in 1956 at the Dartmouth Workshop."""
        
        elif any(keyword in question_lower for keyword in [
            'machine learning', 'ml', 'learning algorithms'
        ]):
            return """Machine Learning is a subset of AI that involves algorithms that improve through experience. It's one of the key concepts in AI, enabling systems to learn patterns from data without being explicitly programmed."""
        
        elif any(keyword in question_lower for keyword in [
            'neural network', 'deep learning', 'neural nets'
        ]):
            return """Neural Networks are computing systems inspired by biological neural networks. They consist of interconnected nodes or 'neurons' that process information using connectionist approaches. They're fundamental to deep learning and modern AI systems."""
        
        elif any(keyword in question_lower for keyword in [
            'application', 'use case', 'example'
        ]):
            return """AI is used in various fields including healthcare, finance, transportation, and entertainment. Common applications include virtual assistants, recommendation systems, autonomous vehicles, and medical diagnosis tools."""
        
        elif any(keyword in question_lower for keyword in [
            'future', 'outlook', 'trend'
        ]):
            return """The future of AI looks promising with continued advancements in deep learning, quantum computing integration, and more sophisticated AI systems that can solve increasingly complex problems."""
        
        else:
            return """I found information about AI in the document. The document covers key concepts like Machine Learning, Neural Networks, Natural Language Processing, Computer Vision, and Robotics. It also discusses applications in various fields and future outlook. Could you be more specific about what aspect you'd like to know about?"""

def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = DemoRAGSystem()
        st.session_state.processed_files = []
        st.session_state.chat_history = []
        st.session_state.current_question = ""

def main():
    """Main Streamlit application"""
    st.set_page_config(
        page_title="ChatWithYourPDF Demo",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Custom CSS
    st.markdown("""
    <style>
        .chat-container {
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        .message {
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            max-width: 70%;
        }
        .user-message {
            background-color: #E3F2FD;
            margin-left: auto;
            text-align: left;
        }
        .assistant-message {
            background-color: #F0F0F0;
            margin-right: auto;
            text-align: left;
            border: 1px solid #E0E0E0;
        }
        .uploaded-file {
            background-color: #E8F5E8;
            padding: 10px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .demo-notice {
            background-color: #FFF3CD;
            padding: 10px;
            border-radius: 5px;
            border-left: 4px solid #4CAF50;
            margin: 20px 0;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("📚 ChatWithYourPDF - Demo Version")
    st.markdown("### Talk to your PDF using RAG (Retrieval-Augmented Generation)")
    
    # Demo notice
    st.markdown("""
    <div class="demo-notice">
        <strong>🎭 Demo Mode:</strong> This is a demonstration version that uses mock data 
        instead of real OpenAI API. Upload any PDF to see the demo in action!
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("📄 PDF Upload")
        
        uploaded_file = st.file_uploader(
            "Choose a PDF file (any PDF works in demo)",
            type=['pdf'],
            help="Upload a PDF document to chat with"
        )
        
        if uploaded_file is not None:
            file_name = uploaded_file.name
            
            if file_name not in st.session_state.processed_files:
                with st.spinner(f"Processing {file_name}..."):
                    if st.session_state.rag_system.process_pdf(uploaded_file.getvalue()):
                        st.session_state.processed_files.append(file_name)
                        st.success(f"✅ Successfully processed: {file_name}")
                        st.rerun()
                    else:
                        st.error(f"❌ Failed to process: {file_name}")
            else:
                st.info(f"📄 Already processed: {file_name}")
        
        st.header("📊 Processing Info")
        
        if st.session_state.processed_files:
            st.write(f"**Processed Files:** {len(st.session_state.processed_files)}")
            for file in st.session_state.processed_files:
                st.write(f"• {file}")
                
            if st.session_state.rag_system.documents:
                st.write(f"**Total Chunks:** {len(st.session_state.rag_system.documents)}")
                st.write(f"**Sample Topics:** AI, Machine Learning, Neural Networks, Applications")
        else:
            st.write("No PDF processed yet")
        
        st.header("⚙️ Settings")
        chunk_size = st.slider(
            "Chunk Size", 
            min_value=500, 
            max_value=2000, 
            value=1000,
            help="Number of characters per chunk"
        )
    
    # Main chat interface
    st.header("💬 Chat with your PDF")
    
    # Display chat history
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="chat-container">
                    <div class="message user-message">
                        <strong>You:</strong> {message["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="chat-container">
                    <div class="message assistant-message">
                        <strong>Assistant:</strong> {message["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    # Chat input
    st.markdown("---")
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_question = st.text_input(
            "Ask a question about your PDF:",
            key="question_input",
            placeholder="Try: 'What is AI?' or 'What is machine learning?'",
            value=st.session_state.current_question
        )
    
    with col2:
        ask_button = st.button("Ask", type="primary")
    
    # Handle question submission
    if ask_button or (user_question and st.session_state.current_question != user_question):
        if user_question.strip():
            if not st.session_state.processed_files:
                st.error("Please upload a PDF file first!")
                st.stop()
            
            st.session_state.current_question = user_question
            
            # Add user message to history
            st.session_state.chat_history.append({
                "role": "user", 
                "content": user_question
            })
            
            # Get AI response
            with st.spinner("Thinking..."):
                response = st.session_state.rag_system.query(user_question)
            
            # Add assistant response to history
            st.session_state.chat_history.append({
                "role": "assistant", 
                "content": response
            })
            
            # Clear input
            st.session_state.current_question = ""
            
            # Rerun to update UI
            st.rerun()
    
    # Sample questions
    st.markdown("---")
    st.subheader("💡 Try these sample questions:")
    sample_questions = [
        "What is artificial intelligence?",
        "What is machine learning?",
        "How do neural networks work?",
        "What are the applications of AI?",
        "What is the future outlook for AI?"
    ]
    
    for question in sample_questions:
        if st.button(question, key=f"sample_{question}"):
            st.session_state.current_question = question
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🎭 <strong>Demo Version</strong> - Mock responses without OpenAI API</p>
        <p>🤖 Powered by Retrieval-Augmented Generation (RAG)</p>
        <p>To use with real AI responses, add your OpenAI API key to .env file</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()