#!/bin/bash

# HunyuanVideo-1.5 Web Interface Launcher for Linux/Mac
# Run: chmod +x run.sh && ./run.sh

echo "============================================"
echo "  HunyuanVideo-1.5 Web Interface"
echo "  AI Video Generation"
echo "============================================"
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "[ERROR] Virtual environment not found!"
    echo "Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Set environment variables for optimal performance
echo "Setting up environment..."
export PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True,max_split_size_mb:128"
export CUDA_VISIBLE_DEVICES=0

# Check for GPU memory mode
echo ""
echo "Select GPU Memory Mode:"
echo "[1] Full Mode (24GB+ VRAM) - Best quality"
echo "[2] Medium Mode (16GB+ VRAM) - Balanced"
echo "[3] Low VRAM Mode (8GB+ VRAM) - Memory optimized"
echo ""
read -p "Enter choice (1-3, default=2): " VRAM_MODE

case $VRAM_MODE in
    1)
        LOW_VRAM="false"
        OFFLOAD="false"
        echo "Using Full Mode"
        ;;
    3)
        LOW_VRAM="true"
        OFFLOAD="true"
        echo "Using Low VRAM Mode"
        ;;
    *)
        LOW_VRAM="false"
        OFFLOAD="true"
        echo "Using Medium Mode"
        ;;
esac

echo ""
echo "Starting web interface..."
echo ""
echo "============================================"
echo "  Open your browser to: http://localhost:7860"
echo "  Press Ctrl+C to stop the server"
echo "============================================"
echo ""

# Launch the web interface
python3 webui.py --low-vram="$LOW_VRAM" --offload="$OFFLOAD"
