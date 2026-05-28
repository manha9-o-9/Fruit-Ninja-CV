# ⚔️🍎🥝🍉💣 FRUIT NINJA CV 🍎🥝🍉💣⚔️

A real-time, gesture-controlled **Fruit Ninja** game built using **Computer Vision**, powered by **OpenCV**, **MediaPipe Hand Tracking**, and **Pygame Audio**. Slice virtual fruits on your webcam feed using only your hand gestures!

---

## 🚀 Features

- **Gesture Control**: Slice fruits in real-time by moving your index finger in front of your camera. Uses MediaPipe's single-hand tracking for ultra-low latency gesture input.
- **Dynamic Physics & Spawning**: Fruits are spawned in random batch patterns (left, middle, right) and thrown upwards at varying angles, decelerating under simulated gravity before falling back off-screen.
- **Real-Time Image Slicing**: OpenCV dynamically splits sliced fruits vertically in half on-the-fly (`left_half` and `right_half`) with random outward horizontal velocities.
- **Neon Blade Trails**: A beautiful multi-layered glowing blade trail (white core + cyan/yellow outer glow) follows your index finger tip as you slice.
- **Sound Effects**: Plays realistic slicing audio  and explosion sound effects for bombs using `pygame.mixer`.
- **Interactive UI**:
  - Floating score indicators (+points for slicing, -10 for bombs) floating upward and fading out.
  - A red-wash screen glow effect when hitting bombs.
  - Game Over states and real-time score overlays.

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd FruitNinjaCV
```

### 2. Set Up a Virtual Environment
Create and activate a virtual environment to isolate the project dependencies:

- **Windows (Command Prompt):**
  ```cmd
  python -m venv venv
  venv\Scripts\activate
  ```
- **Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Install Dependencies
Once the virtual environment is activated, install all required packages from [requirements.txt]
```bash
pip install -r requirements.txt
```

---

## 🎮 How to Play

1. Run the application:
   ```bash
   python main.py
   ```
2. Position yourself in front of your camera. Ensure there is adequate lighting.
3. Raise one hand to the camera view. The system will detect your hand and track your index finger tip.
4. Swipe your index finger to cut fruits!
   - 🥝 **Special Half-Cut Fruits**: Award **+8 points**.
   - 🍎 **Regular Fruits**: Award **+4 points**.
   - 💣 **Bombs**: Hitting a bomb costs **-10 points**
5. If your score falls to or below **0**, the game is over.
6. Press `ESC` at any time to exit the game.
