#!/bin/bash

# HunyuanVideo-1.5 Easy Installer for Linux/Mac
# Run: chmod +x setup.sh && ./setup.sh

echo "============================================"
echo "  HunyuanVideo-1.5 Easy Installer"
echo "  AI Video Generation Made Simple"
echo "============================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python installation
echo "[1/7] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] Python 3 is not installed!${NC}"
    echo "Please install Python 3.10+ from https://python.org"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
echo "Found Python $PYTHON_VERSION"

# Check Python version >= 3.10
python3 -c "import sys; exit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${RED}[ERROR] Python 3.10 or higher is required!${NC}"
    echo "Your version: $PYTHON_VERSION"
    exit 1
fi
echo -e "${GREEN}[OK] Python version is compatible.${NC}"
echo ""

# Check for NVIDIA GPU
echo "[2/7] Checking for NVIDIA GPU..."
if ! command -v nvidia-smi &> /dev/null; then
    echo -e "${YELLOW}[WARNING] NVIDIA GPU not detected or drivers not installed.${NC}"
    echo "This application requires an NVIDIA GPU with CUDA support."
    read -p "Continue anyway? (y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo -e "${GREEN}[OK] NVIDIA GPU detected.${NC}"
    nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
fi
echo ""

# Create virtual environment
echo "[3/7] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}[ERROR] Failed to create virtual environment!${NC}"
        exit 1
    fi
    echo -e "${GREEN}[OK] Virtual environment created.${NC}"
fi
echo ""

# Activate virtual environment
echo "[4/7] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo -e "${RED}[ERROR] Failed to activate virtual environment!${NC}"
    exit 1
fi
echo -e "${GREEN}[OK] Virtual environment activated.${NC}"
echo ""

# Upgrade pip
echo "[5/7] Upgrading pip..."
pip install --upgrade pip
echo ""

# Install PyTorch with CUDA
echo "[6/7] Installing PyTorch with CUDA support..."
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}[WARNING] Failed to install PyTorch with CUDA 12.1${NC}"
    echo "Trying CUDA 11.8..."
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
fi
echo ""

# Install requirements
echo "[7/7] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}[WARNING] Failed to install some dependencies.${NC}"
    echo "Please check requirements.txt and try again."
fi
echo ""

# Clone HunyuanVideo if not exists
if [ ! -d "HunyuanVideo-1.5" ]; then
    echo "Cloning HunyuanVideo-1.5 repository..."
    git clone https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5.git
    if [ $? -ne 0 ]; then
        echo -e "${RED}[ERROR] Failed to clone repository. Please install Git.${NC}"
        exit 1
    fi
fi

# Create necessary directories
echo "Creating directories..."
mkdir -p outputs inputs models

echo ""
echo "============================================"
echo "  Installation Complete!"
echo "============================================"
echo ""
echo "Next steps:"
echo "1. Download models from Hugging Face (see README.md)"
echo "2. Run './run.sh' to start the web interface"
echo ""
echo "[NOTE] First run will download additional models automatically."
echo ""
