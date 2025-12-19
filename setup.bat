@echo off
title HunyuanVideo-1.5 Setup
color 0A

echo ============================================
echo   HunyuanVideo-1.5 Easy Installer
echo   AI Video Generation Made Simple
echo ============================================
echo.

:: Check for admin rights
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [WARNING] Not running as administrator.
    echo Some features may require admin rights.
    echo.
)

:: Check Python installation
echo [1/7] Checking Python installation...
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from https://python.org
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Found Python %PYTHON_VERSION%

:: Check if Python version is 3.10+
python -c "import sys; exit(0 if sys.version_info >= (3, 10) else 1)" 2>nul
if %errorLevel% neq 0 (
    echo [ERROR] Python 3.10 or higher is required!
    echo Your version: %PYTHON_VERSION%
    pause
    exit /b 1
)
echo [OK] Python version is compatible.
echo.

:: Check for NVIDIA GPU
echo [2/7] Checking for NVIDIA GPU...
nvidia-smi >nul 2>&1
if %errorLevel% neq 0 (
    echo [WARNING] NVIDIA GPU not detected or drivers not installed.
    echo This application requires an NVIDIA GPU with CUDA support.
    echo Please install NVIDIA drivers from https://nvidia.com/drivers
    echo.
    set /p CONTINUE="Continue anyway? (y/n): "
    if /i not "%CONTINUE%"=="y" exit /b 1
) else (
    echo [OK] NVIDIA GPU detected.
    nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
)
echo.

:: Create virtual environment
echo [3/7] Creating virtual environment...
if exist "venv" (
    echo Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    if %errorLevel% neq 0 (
        echo [ERROR] Failed to create virtual environment!
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created.
)
echo.

:: Activate virtual environment
echo [4/7] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorLevel% neq 0 (
    echo [ERROR] Failed to activate virtual environment!
    pause
    exit /b 1
)
echo [OK] Virtual environment activated.
echo.

:: Upgrade pip
echo [5/7] Upgrading pip...
python -m pip install --upgrade pip
echo.

:: Install PyTorch with CUDA
echo [6/7] Installing PyTorch with CUDA support...
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
if %errorLevel% neq 0 (
    echo [WARNING] Failed to install PyTorch with CUDA 12.1
    echo Trying CUDA 11.8...
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
)
echo.

:: Install requirements
echo [7/7] Installing dependencies...
pip install -r requirements.txt
if %errorLevel% neq 0 (
    echo [ERROR] Failed to install some dependencies.
    echo Please check requirements.txt and try again.
)
echo.

:: Clone HunyuanVideo if not exists
if not exist "HunyuanVideo-1.5" (
    echo Cloning HunyuanVideo-1.5 repository...
    git clone https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5.git
    if %errorLevel% neq 0 (
        echo [ERROR] Failed to clone repository. Please install Git.
        pause
        exit /b 1
    )
)

:: Create necessary directories
echo Creating directories...
if not exist "outputs" mkdir outputs
if not exist "inputs" mkdir inputs
if not exist "models" mkdir models

echo.
echo ============================================
echo   Installation Complete!
echo ============================================
echo.
echo Next steps:
echo 1. Download models from Hugging Face (see README.md)
echo 2. Run 'run.bat' to start the web interface
echo.
echo [NOTE] First run will download additional models automatically.
echo.
pause
