@echo off
title HunyuanVideo-1.5 Web Interface
color 0B

echo ============================================
echo   HunyuanVideo-1.5 Web Interface
echo   AI Video Generation
echo ============================================
echo.

:: Check if venv exists
if not exist "venv" (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Set environment variables for optimal performance
echo Setting up environment...
set PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True,max_split_size_mb:128
set CUDA_VISIBLE_DEVICES=0

:: Check for low VRAM mode
echo.
echo Select GPU Memory Mode:
echo [1] Full Mode (24GB+ VRAM) - Best quality
echo [2] Medium Mode (16GB+ VRAM) - Balanced
echo [3] Low VRAM Mode (8GB+ VRAM) - Memory optimized
echo.
set /p VRAM_MODE="Enter choice (1-3, default=2): "

if "%VRAM_MODE%"=="1" (
    set LOW_VRAM=false
    set OFFLOAD=false
    echo Using Full Mode
) else if "%VRAM_MODE%"=="3" (
    set LOW_VRAM=true
    set OFFLOAD=true
    echo Using Low VRAM Mode
) else (
    set LOW_VRAM=false
    set OFFLOAD=true
    echo Using Medium Mode
)

echo.
echo Starting web interface...
echo.
echo ============================================
echo   Open your browser to: http://localhost:7860
echo   Press Ctrl+C to stop the server
echo ============================================
echo.

:: Launch the web interface
python webui.py --low-vram=%LOW_VRAM% --offload=%OFFLOAD%

if %errorLevel% neq 0 (
    echo.
    echo [ERROR] Web interface crashed or failed to start.
    echo Check the error messages above.
    pause
)
