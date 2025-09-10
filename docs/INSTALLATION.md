# Installation Guide

## Prerequisites

- Python 3.8 or higher
- Webcam or camera device
- Windows 10/11, macOS, or Linux

## Quick Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-blackjack.git
   cd ai-blackjack
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python src/game/game_final.py
   ```

## Alternative Installation Methods

### Using pip (if published to PyPI)
```bash
pip install ai-blackjack
```

### Using conda
```bash
conda create -n ai-blackjack python=3.9
conda activate ai-blackjack
pip install -r requirements.txt
```

## Troubleshooting

### Common Issues

1. **Camera not detected**
   - Check camera permissions
   - Ensure camera is not being used by another application
   - Try different camera indices (0, 1, 2) in the code

2. **Model file not found**
   - Ensure `models/Bobot.h5` exists
   - If missing, run the training script first

3. **Audio issues**
   - Check audio file paths in `assets/audio/`
   - Ensure audio files are in supported formats (MP3, WAV)

4. **Performance issues**
   - Close unnecessary applications
   - Use good lighting for better card detection
   - Reduce camera resolution if needed

### Dependencies Issues

If you encounter issues with specific packages:

```bash
# For OpenCV issues
pip install opencv-python-headless

# For TensorFlow issues
pip install tensorflow-cpu  # For CPU-only systems

# For Pygame issues
pip install pygame --upgrade
```

## Development Setup

For development and contributing:

1. **Install development dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

2. **Run tests**
   ```bash
   pytest
   ```

3. **Format code**
   ```bash
   black src/
   ```

4. **Lint code**
   ```bash
   flake8 src/
   ```

## System Requirements

### Minimum Requirements
- Python 3.8+
- 4GB RAM
- 1GB free disk space
- Webcam
- Any modern operating system

### Recommended Requirements
- Python 3.9+
- 8GB RAM
- 2GB free disk space
- HD webcam (720p or higher)
- Good lighting conditions
- Dedicated graphics card (for faster processing)

## Platform-Specific Notes

### Windows
- Install Visual C++ Redistributable if you encounter DLL errors
- Use PowerShell or Command Prompt for installation

### macOS
- Install Xcode Command Line Tools: `xcode-select --install`
- May need to install additional dependencies via Homebrew

### Linux
- Install system dependencies:
  ```bash
  sudo apt-get update
  sudo apt-get install python3-dev python3-pip libopencv-dev
  ```
