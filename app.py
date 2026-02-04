import os
import logging
import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
import numpy as np
import faiss
import openai
from io import BytesIO

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PDFProcessor:
    """Handles PDF text extraction and chunking"""
    
    def extract_text(self, pdf_bytes):
        """Extract text from PDF bytes"""
        try:
            pdf_stream = BytesIO(pdf_bytes)
            pdf_reader = PdfReader(pdf_stream)
            text = ""
            for page in pdf_reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted
            return text
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {e}")
            return ""

    def split_text_into_chunks(self, text, chunk_size=1000, overlap=100):
        """Split text into manageable chunks"""
        chunks = []
        if not text:
            return chunks
            
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        
        logger.info(f"Split text into {len(chunks)} chunks")
        return chunks

class VectorStore:
    """Handles embeddings and FAISS index"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        if not self.api_key:
             logger.warning("OPENAI_API_KEY NOT FOUND")
        self.client = openai.OpenAI(api_key=self.api_key)
        self.embed_model = "text-embedding-ada-002"
        self.index = None
        self.documents = []

    def get_embedding(self, text):
        """Get embedding for text"""
        try:
            response = self.client.embeddings.create(
                model=self.embed_model,
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            logger.error(f"Error getting embedding: {e}")
            return None

    def create_index(self, chunks):
        """Create FAISS index from documents"""
        if not chunks:
            return False
        
        self.documents = chunks
        embeddings = []
        for doc in chunks:
            embedding = self.get_embedding(doc)
            if embedding:
                embeddings.append(np.array(embedding, dtype='float32'))
        
        if not embeddings:
            return False
        
        embeddings_matrix = np.vstack(embeddings)
        dimension = embeddings_matrix.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings_matrix)
        return True

    def similarity_search(self, query, k=3):
        """Perform similarity search"""
        if self.index is None:
            return []
        
        query_embedding = self.get_embedding(query)
        if query_embedding is None:
            return []
            
        query_vector = np.array([query_embedding], dtype='float32')
        distances, indices = self.index.search(query_vector, min(k, len(self.documents)))
        
        results = []
        for idx in indices[0]:
            if idx != -1 and idx < len(self.documents):
                results.append(self.documents[idx])
        return results

class RAGSystem:
    """Orchestrates the RAG pipeline"""
    
    def __init__(self):
        self.pdf_processor = PDFProcessor()
        self.vector_store = VectorStore()
        self.chat_model = "gpt-3.5-turbo"

    def process_pdf(self, pdf_bytes):
        """Process PDF and prepare vector store"""
        if isinstance(pdf_bytes, str): # Handle file path for CLI
            with open(pdf_bytes, 'rb') as f:
                content = f.read()
        else:
            content = pdf_bytes

        text = self.pdf_processor.extract_text(content)
        if not text:
            return False
        chunks = self.pdf_processor.split_text_into_chunks(text)
        return self.vector_store.create_index(chunks)

    def query(self, question):
        """Query the system for an answer"""
        if not self.vector_store.index:
            return "Please upload and process a PDF document first."
            
        context_chunks = self.vector_store.similarity_search(question)
        if not context_chunks:
            return "I don't know based on the provided document."
            
        context = "\n\n".join(context_chunks)
        prompt = f"""Use the following context to answer the question. If the answer is not in the context, say "I don't know based on the provided document."

Context:
{context}

Question: {question}
Answer:"""

        try:
            response = self.vector_store.client.chat.completions.create(
                model=self.chat_model,
                messages=[
                    {"role": "system", "content": "You are a helpful document analysis assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"Error generating answer: {e}")
            return "Error generating answer."

def initialize_session_state():
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = RAGSystem()
        st.session_state.processed_files = []
        st.session_state.chat_history = []

def main():
    st.set_page_config(
        page_title="ChatWithYourPDF - Talk to your PDF",
        page_icon="📚",
        layout="wide"
    )
    
    initialize_session_state()
    
    st.title("📚 ChatWithYourPDF")
    st.markdown("### Talk to your PDF using RAG (Retrieval-Augmented Generation)")
    
    with st.sidebar:
        st.header("📄 PDF Upload")
        uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'])
        
        if uploaded_file:
            if uploaded_file.name not in st.session_state.processed_files:
                with st.spinner(f"Processing {uploaded_file.name}..."):
                    if st.session_state.rag_system.process_pdf(uploaded_file.getvalue()):
                        st.session_state.processed_files.append(uploaded_file.name)
                        st.success("✅ Successfully processed!")
                    else:
                        st.error("❌ Failed to process.")
        
        if st.session_state.processed_files:
            st.write("**Processed Files:**")
            for f in st.session_state.processed_files:
                st.write(f"• {f}")

    st.header("💬 Chat with your PDF")
    
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about your PDF"):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_system.query(prompt)
                st.markdown(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()