import os
import sys
import logging
from app import RAGSystem

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    """Command-line interface for ChatWithYourPDF"""
    
    if len(sys.argv) < 2:
        print("Usage: python cli.py <pdf_path> [question]")
        print("Example: python cli.py document.pdf 'What is the main topic?'")
        return
    
    pdf_path = sys.argv[1]
    question = sys.argv[2] if len(sys.argv) > 2 else "Summarize this document"
    
    if not os.path.exists(pdf_path):
        print(f"Error: File '{pdf_path}' not found")
        return
    
    if not pdf_path.endswith('.pdf'):
        print("Error: Please provide a PDF file")
        return
    
    print(f"📚 ChatWithYourPDF CLI")
    print(f"📄 Processing: {pdf_path}")
    print(f"❓ Question: {question}")
    print("-" * 50)
    
    try:
        # Initialize RAG system
        rag_system = RAGSystem()
        
        # Process PDF
        print("🔄 Processing PDF and creating index...")
        if not rag_system.process_pdf(pdf_path):
            print("❌ Failed to process PDF")
            return
        
        # Query the system
        print("💬 Generating answer...")
        answer = rag_system.query(question)
        
        print("-" * 50)
        print(f"🤖 Answer: {answer}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        logger.error(f"CLI Error: {e}")

if __name__ == "__main__":
    main()