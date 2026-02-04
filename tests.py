import unittest
import os
import tempfile
from unittest.mock import patch, MagicMock
import numpy as np
import sys
from io import BytesIO

# Add directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import PDFProcessor, VectorStore, RAGSystem

class TestPDFProcessor(unittest.TestCase):
    """Test PDF processing functionality"""
    
    def setUp(self):
        self.processor = PDFProcessor()
        self.sample_text = "This is a sample document for testing. " * 50
    
    def test_text_chunking(self):
        """Test text splitting into chunks"""
        chunks = self.processor.split_text_into_chunks(self.sample_text)
        
        self.assertGreater(len(chunks), 1)
        # Check that all text is covered (allowing for some differences due to splitting)
        combined_text = "".join(chunks)
        self.assertIn("This is a sample document for testing.", combined_text)
    
    def test_chunk_size_limit(self):
        """Test chunk size limits"""
        chunks = self.processor.split_text_into_chunks(self.sample_text, chunk_size=100)
        
        for chunk in chunks:
            self.assertLessEqual(len(chunk), 100)

class TestVectorStore(unittest.TestCase):
    """Test vector store functionality"""
    
    def setUp(self):
        with patch('openai.OpenAI') as mock_openai:
            self.vector_store = VectorStore()
            self.vector_store.client = MagicMock()
            
    def test_get_embedding(self):
        """Test embedding retrieval"""
        mock_response = MagicMock()
        mock_response.data = [MagicMock(embedding=[0.1] * 1536)]
        self.vector_store.client.embeddings.create.return_value = mock_response
        
        embedding = self.vector_store.get_embedding("test text")
        self.assertEqual(len(embedding), 1536)
        self.assertEqual(embedding[0], 0.1)

class TestRAGSystem(unittest.TestCase):
    """Test RAG system functionality"""
    
    def setUp(self):
        with patch('openai.OpenAI'):
            self.rag = RAGSystem()
    
    @patch.object(VectorStore, 'similarity_search')
    @patch.object(VectorStore, 'get_embedding')
    def test_query_no_docs(self, mock_embed, mock_search):
        """Test query with no documents processed"""
        self.rag.vector_store.index = None
        answer = self.rag.query("test question")
        self.assertEqual(answer, "Please upload and process a PDF document first.")

    @patch.object(VectorStore, 'similarity_search')
    def test_query_no_relevant_docs(self, mock_search):
        """Test query with no relevant documents found"""
        self.rag.vector_store.index = MagicMock()
        mock_search.return_value = []
        answer = self.rag.query("test question")
        self.assertEqual(answer, "I don't know based on the provided document.")

if __name__ == '__main__':
    unittest.main()