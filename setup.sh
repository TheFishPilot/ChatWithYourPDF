#!/bin/bash

# ChatWithYourPDF Setup Script
echo "🚀 Setting up ChatWithYourPDF..."

# Check if Python 3.8+ is installed
python_version=$(python3 -c "import sys; print('.'.join(map(str, sys.version_info[:2])))")
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then
    echo "✅ Python $python_version detected"
else
    echo "❌ Python $required_version+ required. Found: $python_version"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create environment file
if [ ! -f .env ]; then
    echo "📝 Creating environment file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your OpenAI API key"
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p faiss_index
mkdir -p logs

# Set permissions
echo "🔒 Setting permissions..."
chmod +x cli.py
chmod 600 .env 2>/dev/null || true

echo "✅ Setup complete!"
echo ""
echo "🎯 Next steps:"
echo "1. Edit .env file with your OpenAI API key"
echo "2. Activate virtual environment: source venv/bin/activate"
echo "3. Run Streamlit app: streamlit run app.py"
echo "4. Or use CLI: python cli.py document.pdf 'your question'"
echo ""
echo "📚 Happy chatting with your documents!"