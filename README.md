# 🎰 AI-Powered Blackjack Game

A complete computer vision and machine learning project that creates an interactive Blackjack game using real-time card detection from a webcam.

## 🚀 Features

- **Real-time Card Detection**: Uses computer vision to detect playing cards from webcam feed
- **AI Classification**: Deep learning CNN model trained to recognize 52 playing cards + closed cards
- **Complete Blackjack Game**: Full implementation of Blackjack rules with betting system
- **Modern UI**: Professional gaming interface with Pygame
- **Audio Feedback**: Background music and sound effects
- **Data Collection Tools**: Built-in tools for creating and augmenting training datasets

## 📁 Project Structure

```
ai-blackjack/
├── src/                          # Source code
│   ├── data_collection/          # Data collection tools
│   │   └── card_detector.py      # KARTU DETEKSI.py
│   ├── training/                 # Model training
│   │   ├── classifier.py         # KLASIFIKASI.py
│   │   └── train_model.py        # TRAINING.py
│   ├── detection/                # Card detection
│   │   └── card_detection.py     # DETEKSI FIX.py
│   └── game/                     # Game implementations
│       ├── game_basic.py         # GAME.py
│       ├── game_improved.py      # GAME FIX.py
│       └── game_final.py         # GAME FIX BANGET.py
├── assets/                       # Game assets
│   ├── fonts/                    # Font files
│   ├── audio/                    # Sound files
│   └── images/                   # Background images
├── models/                       # Trained models
│   └── Bobot.h5                 # Pre-trained CNN model
├── dataset/                      # Training dataset
│   └── CardDataSet/             # Card images organized by type
├── docs/                         # Documentation
├── requirements.txt              # Python dependencies
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-blackjack.git
   cd ai-blackjack
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python src/game/game_final.py
   ```

## 🎮 Usage

### Quick Start (Play the Game)
```bash
python src/game/game_final.py
```

### Complete Workflow

#### 1. Data Collection
```bash
python src/data_collection/card_detector.py
```
- Use webcam to capture card images
- Press `N` for next card, `B` for previous card
- Press `SPACE` to start/stop recording
- Images are automatically saved to `dataset/CardDataSet/`

#### 2. Data Augmentation (Optional)
```python
from src.training.classifier import Augmentasi
Augmentasi("dataset/CardDataSet", "Clubs Two")  # Example
```

#### 3. Model Training
```bash
python src/training/train_model.py
```
- Trains CNN model on collected data
- Saves trained model as `models/Bobot.h5`

#### 4. Test Detection
```bash
python src/detection/card_detection.py
```

#### 5. Play the Game
```bash
python src/game/game_final.py
```

## 🎯 Game Controls

- **Betting**: Click $100 or $1000 bet buttons
- **Hit**: Click HIT button to draw cards
- **Stand**: Click STAND button to end your turn
- **Music**: Press `S` to toggle background music
- **Exit**: Press `ESC` or close window

## 🧠 Technical Details

### Computer Vision Pipeline
1. **Preprocessing**: Grayscale conversion + adaptive thresholding
2. **Detection**: Connected components analysis to find card contours
3. **Classification**: CNN model predicts card type with confidence score
4. **Integration**: Real-time detection feeds into game logic

### Model Architecture
- **Type**: Convolutional Neural Network (CNN)
- **Input**: 128x128x3 RGB images
- **Architecture**: 3 Conv2D + MaxPooling layers + Dense layers
- **Output**: 53 classes (52 cards + closed card)
- **Framework**: TensorFlow/Keras

### Game Logic
- **Scoring**: Ace=11, Face cards=10, Number cards=face value
- **States**: Start → Betting → Player Drawing → Dealer Drawing → Player Turn → Dealer Turn → Win/Lose
- **Win Conditions**: 21 = instant win, >21 = bust, higher score wins

## 📊 Dataset

The project includes a pre-trained model trained on:
- **53 card categories**: 52 playing cards + "Closed Card"
- **~1000+ images** per category
- **Data augmentation**: Rotation, brightness, zoom, translation
- **Organized structure**: Each card type in separate folder

## 🎨 Customization

### Adding New Cards
1. Add new card names to `label_kelas` in all files
2. Collect training data using `card_detector.py`
3. Retrain model with `train_model.py`

### UI Customization
- Modify colors, fonts, and layouts in `game_final.py`
- Add new audio files to `assets/audio/`
- Replace background image in `assets/images/`

## 🐛 Troubleshooting

### Common Issues
1. **Camera not detected**: Check camera permissions and USB connection
2. **Model not found**: Ensure `Bobot.h5` is in the correct directory
3. **Poor detection**: Improve lighting and card positioning
4. **Audio issues**: Check audio file paths and formats

### Performance Tips
- Use good lighting for better card detection
- Position cards clearly in the detection area
- Close unnecessary applications for better performance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenCV for computer vision capabilities
- TensorFlow/Keras for deep learning framework
- Pygame for game development
- The playing card dataset contributors


⭐ Star this repository if you found it helpful!
