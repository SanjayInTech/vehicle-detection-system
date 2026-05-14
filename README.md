# Vehicle Detection, Classification and Counting

A computer vision system that processes traffic video to detect, classify, and count vehicles using OpenCV.

## Tech Stack
- Python, OpenCV
- MOG2 Background Subtraction
- Contour Detection
- Morphological Operations

## Features
- Real-time vehicle detection from video input
- Vehicle tracking with direction detection (up/down)
- Vehicle classification and counting
- MOG2 background subtraction for moving object detection
- Age-out logic for tracked vehicles

## Project Structure
```
vehicle-detection-system/
├── Programs/
│   ├── main.py              # Main detection & counting pipeline
│   ├── vehicles.py          # Car class with tracking and direction logic
│   └── Updated/             # Alternative modular version
├── Videos/
│   ├── video.mp4            # Sample traffic video
│   └── video1.mp4           # Sample traffic video
├── run_detection.py         # Launcher script
├── RUN_DASHBOARD.bat        # Windows batch launcher
├── RUN_DETECTION.bat        # Windows batch launcher
└── SYSTEM_WORKFLOW.md       # Workflow documentation
```

## Setup
```bash
pip install opencv-python numpy
```

## Usage
```bash
python run_detection.py
# OR
python Programs/main.py
```

Double-click `RUN_DETECTION.bat` on Windows to launch directly.

## Workflow
Video Input → Frame Extraction → Grayscale + Blur → MOG2 Background Subtraction → Binarization → Morphological Opening/Closing → Contour Detection → Vehicle Tracking → Classification → Counting (Up/Down)

## Credits
Original source: [HimaRaniMathews/Vehicle-Detection-Classification-and-Counting](https://github.com/HimaRaniMathews/Vehicle-Detection-Classification-and-Counting)
