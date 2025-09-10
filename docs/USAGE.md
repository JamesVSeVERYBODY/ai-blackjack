# Usage Guide

## Quick Start

### Play the Game
```bash
python src/game/game_final.py
```

### Collect Training Data
```bash
python src/data_collection/card_detector.py
```

### Train the Model
```bash
python src/training/train_model.py
```

### Test Card Detection
```bash
python src/detection/card_detection.py
```

## Detailed Usage

### 1. Data Collection

The `card_detector.py` script helps you collect training data for the AI model.

**Controls:**
- `SPACE`: Start/stop recording
- `N`: Next card type
- `B`: Previous card type
- `ESC`: Exit

**Steps:**
1. Run the script
2. Position a card in the detection area (red rectangle)
3. Press `SPACE` to start recording
4. Move the card around to capture different angles
5. Press `N` to move to the next card type
6. Repeat for all 53 card types (52 cards + closed card)

### 2. Model Training

The `train_model.py` script trains the CNN model on your collected data.

**Features:**
- Automatic data loading from `dataset/CardDataSet/`
- 15 epochs of training
- Saves model as `models/Bobot.h5`
- Progress monitoring

**Customization:**
- Edit `JumlahEpoh` to change training epochs
- Modify `LabelKelas` to add/remove card types
- Adjust model architecture in `classifier.py`

### 3. Card Detection Testing

The `card_detection.py` script tests the trained model on live camera feed.

**Features:**
- Real-time card detection
- Confidence score display
- Bounding box visualization
- Performance monitoring

### 4. Playing the Game

The `game_final.py` script runs the complete Blackjack game.

**Game Controls:**
- **Mouse**: Click buttons for all interactions
- **S Key**: Toggle background music
- **ESC Key**: Exit game

**Game Flow:**
1. **Betting Phase**: Choose $100 or $1000 bet
2. **Player Drawing**: Click HIT to draw your first two cards
3. **Player Turn**: Hit to draw more cards or Stand to end turn
4. **Dealer Turn**: Automatic dealer play
5. **Results**: Win/Lose determination and money update
6. **Play Again**: Click to start new round

## Game Versions

### Basic Version (`game_basic.py`)
- Simple integer-based scoring
- Basic UI
- Minimal features

### Improved Version (`game_improved.py`)
- List-based card tracking
- Better UI layout
- Enhanced game logic

### Final Version (`game_final.py`)
- Modern UI with animations
- Audio feedback
- Complete feature set
- Professional polish

## Customization

### Adding New Card Types

1. **Update Labels**: Add new card names to `label_kelas` in all files
2. **Collect Data**: Use `card_detector.py` to collect images
3. **Retrain Model**: Run `train_model.py` with updated labels
4. **Update Game Logic**: Modify card value mappings if needed

### UI Customization

**Colors and Styling:**
- Edit color values in `draw_modern_button()` function
- Modify button sizes and positions
- Change font files in `assets/fonts/`

**Audio:**
- Replace audio files in `assets/audio/`
- Update file paths in the code
- Add new sound effects

**Background:**
- Replace `assets/images/blackjack.jpg`
- Adjust image scaling in the code
- Add new visual elements

### Model Customization

**Architecture Changes:**
- Modify `ModelDeepLearningCNN()` in `classifier.py`
- Add/remove layers as needed
- Adjust hyperparameters

**Training Parameters:**
- Change epochs in `train_model.py`
- Adjust batch size and learning rate
- Add data augmentation techniques

## Performance Optimization

### For Better Detection
- Use good, even lighting
- Position cards clearly in detection area
- Avoid shadows and reflections
- Use high-contrast backgrounds

### For Better Performance
- Close unnecessary applications
- Use lower camera resolution if needed
- Reduce model complexity for faster inference
- Use GPU acceleration if available

## Troubleshooting

### Game Issues
- **Cards not detected**: Check lighting and positioning
- **Wrong card recognition**: Retrain model with more data
- **Game crashes**: Check file paths and dependencies
- **Audio not working**: Verify audio file paths and formats

### Detection Issues
- **Poor accuracy**: Collect more training data
- **Slow detection**: Reduce image resolution or model complexity
- **No detection**: Check camera connection and permissions

### Training Issues
- **Out of memory**: Reduce batch size or image resolution
- **Poor convergence**: Adjust learning rate or add more data
- **Long training time**: Use GPU acceleration or reduce epochs

## Advanced Usage

### Batch Processing
```python
# Process multiple images
from src.training.classifier import Klasifikasi
files, scores, classes = Klasifikasi("dataset/CardDataSet", "test_folder", label_kelas, model)
```

### Model Evaluation
```python
# Evaluate model performance
from src.training.classifier import LoadModel
model = LoadModel("models/Bobot.h5")
# Add evaluation code here
```

### Custom Data Augmentation
```python
# Apply custom augmentation
from src.training.classifier import Augmentasi
Augmentasi("dataset/CardDataSet", "Clubs Two")
```
