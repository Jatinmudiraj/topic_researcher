#!/bin/bash

# Configuration and Environment Setup Script for Topic Researcher Engine
# Author: Jatin Mudiraj (via Antigravity AI)

# Color Codes
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}--- Starting Environment Setup for Topic Researcher ---${NC}"

# 1. Check Python installation
if ! command -v python3 &> /dev/null
then
    echo -e "${RED}Error: Python3 is not installed.${NC} Please install it."
    exit 1
fi

# 2. Check for Pip
if ! command -v pip &> /dev/null
then
    echo -e "${RED}Error: pip is not installed.${NC}"
    exit 1
fi

# 3. Create a Virtual Environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment 'venv'..."
    python3 -m venv venv
fi

source venv/bin/activate

# 4. Install Dependencies
echo "Installing dependencies (FastAPI, BS4, Search Tools)..."
pip install --upgrade pip
if [ -f "event_merger_tool/requirements.txt" ]; then
    pip install -r event_merger_tool/requirements.txt
else
    # Core dependencies
    pip install fastapi uvicorn requests beautifulsoup4 googlesearch-python python-dotenv
fi

# 5. Create Necessary Directories
echo "Setting up project folders..."
mkdir -p logs
mkdir -p output
mkdir -p data/temp

# 6. Set Up Environment Variables (.env)
if [ ! -f ".env" ]; then
    echo "Generating .env template..."
    cat <<EOT >> .env
# Topic Researcher Configuration
LOG_LEVEL=INFO
DEFAULT_SEARCH_RESULTS=15
TIMEOUT=20
EOT
    echo -e "${GREEN}SUCCESS:${NC} .env file created."
else
    echo ".env file already exists. Skipping..."
fi

echo -e "${GREEN}--- Setup Complete! ---${NC}"
echo "To begin researching, run:"
echo -e "${GREEN}source venv/bin/activate${NC}"
echo "Then start the API server:"
echo -e "${GREEN}cd event_merger_tool && python -m app.main${NC}"
