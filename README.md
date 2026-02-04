# ChatWithYourPDF: Intelligent Document Conversation
**A Streamlit-powered application for chatting with PDF documents using advanced LLM integration.**

## Project Philosophy
**ChatWithYourPDF** reimagines how we interact with static documents. Instead of searching through pages, users can engage in a natural dialogue with their data. It demonstrates proficiency in **RAG (Retrieval-Augmented Generation)** workflows, vector embeddings, and real-time Streamlit UI development.

## Key Features
- **PDF Parsing**: Efficiently extracts text and structure from uploaded PDF files.
- **Contextual Chat**: Uses vector storage to provide precise answers based on document content.
- **Modern UI**: A sleek, dark-themed Streamlit interface with responsive status indicators.
- **Dual Interface**: Supports both a comprehensive web GUI and a lightweight CLI.

## Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white)

- **Python**: Core logic and RAG implementation.
- **Streamlit**: Fast, interactive web dashboard.
- **LangChain**: Orchestration of LLM chains and vector storage.

## How I Built This / Challenges

### Vector Store Management
Ensuring low-latency retrieval while maintaining high accuracy required fine-tuning the chunking strategy and overlap parameters to preserve context for the LLM.

### State Management in Streamlit
Handling chat history and persistent document contexts in the stateless Streamlit environment required robust use of `session_state` to provide a seamless user experience.

## Quick Start

### Prerequisites
- Python 3.9+
- OpenAI API Key

### Installation & Run
```bash
# Clone the repository
git clone https://github.com/yourusername/antigravity-opencode.git
cd ChatWithYourPDF

# Install dependencies
pip install -r requirements.txt

# Start the dashboard
streamlit run app.py
```

### Usage
1. Upload a PDF via the sidebar.
2. Wait for the "Ready" notification.
3. Type questions about the document in the chat input.

## Project Structure
```
ChatWithYourPDF/
├── app.py           # Main Streamlit application
├── cli.py           # Command-line interface
├── demo_app.py      # Extended demo version
└── requirements.txt # Project dependencies
```

## Contributing
Feedback on retrieval accuracy or UI enhancements is welcome.

---