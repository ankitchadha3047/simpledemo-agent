#!/bin/bash

# SimpleDemo Multi-Agent System Setup Script
# This script sets up the environment for the SimpleDemo system

set -e  # Exit on any error

echo "🚀 Setting up SimpleDemo Multi-Agent System"
echo "============================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.8 or higher is required. Current version: $python_version"
    exit 1
fi

echo "✅ Python $python_version is compatible"

# Create virtual environment
echo "🔄 Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "🔄 Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "🔄 Installing requirements..."
pip install -r requirements.txt

# Create .env file from template if it doesn't exist
if [ ! -f .env ] && [ -f env.template ]; then
    echo "📝 Creating .env file from template..."
    cp env.template .env
    echo "✅ .env file created from template"
    echo "⚠️  Please edit .env file with your actual API keys!"
fi

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your Google API key"
echo "2. Run: source .venv/bin/activate"
echo "3. Run: python main.py"
echo ""
echo "For more information, see README.md"
