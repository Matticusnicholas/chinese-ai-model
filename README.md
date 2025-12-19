# HunyuanVideo-1.5 Easy Web Interface

A user-friendly web interface for [Tencent's HunyuanVideo-1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) - Generate stunning AI videos from text or images with just a few clicks!

![HunyuanVideo Demo](https://github.com/Tencent-Hunyuan/HunyuanVideo/raw/main/assets/demo.gif)

## Features

- **One-Click Setup**: Just run `setup.bat` and everything installs automatically
- **Beautiful Web Interface**: Easy-to-use Gradio interface with all options
- **Text to Video**: Generate videos from text descriptions
- **Image to Video**: Animate your images into videos
- **Multiple Resolutions**: Support for 480p and 720p
- **Speed Optimizations**: CFG distillation for 2x faster generation
- **Low VRAM Mode**: Run on GPUs with as little as 8GB VRAM

## Requirements

- **Operating System**: Windows 10/11 (64-bit)
- **GPU**: NVIDIA GPU with CUDA support
  - Minimum: 8GB VRAM (with low VRAM mode)
  - Recommended: 16GB+ VRAM
- **RAM**: 32GB recommended
- **Storage**: ~50GB for models
- **Python**: 3.10 or higher
- **Git**: For cloning repositories

## Quick Start

### 1. Install Prerequisites

Make sure you have these installed:
- [Python 3.10+](https://www.python.org/downloads/) (check "Add Python to PATH" during install)
- [Git](https://git-scm.com/download/win)
- [NVIDIA Drivers](https://www.nvidia.com/drivers) (latest version)

### 2. Setup

```batch
# Clone this repository
git clone https://github.com/yourusername/chinese-ai-model.git
cd chinese-ai-model

# Run the setup script
setup.bat
```

The setup script will:
- Check Python and GPU compatibility
- Create a virtual environment
- Install PyTorch with CUDA
- Install all dependencies
- Clone the HunyuanVideo-1.5 repository

### 3. Download Models

After setup, download the models from Hugging Face:

**Option A: Through the Web Interface**
1. Run `run.bat`
2. Click "Model Management" accordion
3. Click "Download Models"

**Option B: Manual Download**
```batch
# Activate virtual environment
call venv\Scripts\activate

# Download models using huggingface-cli
huggingface-cli download tencent/HunyuanVideo --local-dir models
```

### 4. Generate Videos!

```batch
run.bat
```

Open your browser to http://localhost:7860 and start creating!

## Usage Guide

### Text to Video

1. Select "Text to Video" mode
2. Enter your prompt (be descriptive!)
3. Adjust settings as needed
4. Click "Generate Video"

**Tips for good prompts:**
- Be specific about the scene, lighting, and style
- Include motion descriptions ("walking", "flying", "spinning")
- Mention camera angles if desired ("close-up", "aerial view")

### Image to Video

1. Select "Image to Video" mode
2. Upload your source image
3. Describe the motion you want
4. Click "Generate Video"

### Settings Explained

| Setting | Description | Recommendation |
|---------|-------------|----------------|
| Resolution | Output quality | 480p for faster, 720p for quality |
| Aspect Ratio | Video dimensions | 16:9 for widescreen, 9:16 for mobile |
| Video Length | Number of frames | 65 frames ≈ 2.7 seconds |
| Inference Steps | Generation quality | 50 for balanced, 100 for best |
| Guidance Scale | Prompt adherence | 7.5 is usually good |
| Seed | Reproducibility | -1 for random |

### Optimization Options

| Option | Effect | When to Use |
|--------|--------|-------------|
| CFG Distillation | 2x faster | When speed matters more than quality |
| Sparse Attention | Less VRAM | When running low on GPU memory |
| Super Resolution | Upscales output | Keep enabled for better quality |

## VRAM Modes

When running `run.bat`, you'll be asked to select a VRAM mode:

| Mode | VRAM Required | Quality | Speed |
|------|---------------|---------|-------|
| Full | 24GB+ | Best | Fastest |
| Medium | 16GB+ | Great | Normal |
| Low VRAM | 8GB+ | Good | Slower |

## Troubleshooting

### "CUDA out of memory"
- Select a lower VRAM mode in `run.bat`
- Lower the video resolution to 480p
- Reduce video length
- Enable sparse attention
- Close other GPU-intensive applications

### "Python not found"
- Reinstall Python and check "Add Python to PATH"
- Or manually add Python to your system PATH

### "Generation failed"
- Check if models are downloaded correctly
- Ensure you have enough disk space
- Try with a simpler prompt first

### Slow generation
- Enable CFG Distillation for 2x speedup
- Use 480p resolution
- Reduce inference steps (30-40 still gives good results)

## File Structure

```
chinese-ai-model/
├── setup.bat           # One-click installer
├── run.bat             # Launch the web interface
├── webui.py            # Gradio web interface
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── venv/               # Virtual environment (after setup)
├── models/             # Downloaded models (after setup)
├── outputs/            # Generated videos
├── inputs/             # Input images for I2V
└── HunyuanVideo-1.5/   # Original repo (cloned during setup)
```

## Credits

- **HunyuanVideo-1.5**: [Tencent Hunyuan Team](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5)
- **Web Interface**: This repository
- **Gradio**: [Gradio Team](https://gradio.app)

## License

This web interface is provided for personal and research use. Please refer to the [HunyuanVideo-1.5 License](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/LICENSE) for model usage terms.

## Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/chinese-ai-model/issues)
- **HunyuanVideo Docs**: [Official Documentation](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5)

---

**Happy Video Generating!** 🎬
