# AI-Driven Smart Traffic Intersection Simulator

This project is an intelligent traffic management system that uses YOLOv8 (Computer Vision) to detect vehicles in real-time from a video feed, calculate lane-wise traffic density, and control a simulated traffic intersection using Pygame.

## Features Included
1. **Live Vehicle Detection**: Uses YOLOv8 to detect cars, buses, trucks, and motorcycles.
2. **Lane-Wise Traffic Density**: Segments the video into 4 quadrants (virtual lanes) to count vehicles.
3. **Adaptive Signal System**: Allocates green light time dynamically (`green_time = base_time + vehicle_count`).
4. **Emergency Priority**: Immediately overrides the adaptive logic to grant a GREEN light to any lane detecting an emergency vehicle (ambulance/fire truck).
5. **Real-time Pygame Simulation**: Visually demonstrates traffic lights changing and cars moving and stopping accordingly.
6. **Dashboard Stats**: Real-time FPS, vehicle counts per lane, and active signal display.

## Installation & Setup

1. **Install Python Requirements:**
   Make sure you have Python 3.8+ installed.
   ```bash
   pip install -r requirements.txt
   ```

2. **Download Assets:**
   Run the setup script to download a sample video and the YOLOv8 Nano model weights in your local directories.
   ```bash
   python download_assets.py
   ```

3. **Run the Simulator:**
   Start the main application. This opens an OpenCV visualization window to watch the vision AI working, and a Pygame Window showing the simulation.
   ```bash
   python main.py
   ```
   *Note: Press `q` in the OpenCV window or close the Pygame window to exit.*

## Architecture
- `src/`: Contains AI logic (Detection, Segmentation, Counting, Logic Controller).
- `simulation/`: Contains Pygame visualizer classes (Car, TrafficLight, Simulator).
- `data/` and `models/`: Storage for video and local `.pt` weight files.
- `main.py`: Bridges the YOLO inference thread with the Pygame event loop.
