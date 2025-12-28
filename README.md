# Driver Sleep Detection System

A real-time drowsiness detection system that monitors driver alertness using a webcam and triggers an alarm when drowsiness is detected.

## Overview

This project implements a driver sleep/drowsiness detection system using computer vision techniques. It monitors the driver's eyes through a webcam and calculates the Eye Aspect Ratio (EAR) to determine if the eyes are closed for an extended period, which is an indicator of drowsiness.

## Features

- Real-time face and eye detection using MediaPipe
- Eye Aspect Ratio (EAR) calculation for drowsiness detection
- Visual feedback with EAR values displayed on screen
- Audio alarm when drowsiness is detected
- Clean visualization of eye landmarks
- Configurable thresholds for sensitivity adjustment

## Requirements

- Python 3.7 or higher
- OpenCV (opencv-python)
- MediaPipe
- NumPy
- playsound

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Download the MediaPipe face landmark model:
   - The model file `face_landmarker.task` will be automatically downloaded when you first run the application
   - Alternatively, you can download it manually from [MediaPipe's official repository](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task)

## Usage

1. Ensure your virtual environment is activated:
   ```bash
   venv\Scripts\activate  # On Windows
   ```

2. Run the application:
   ```bash
   python main.py
   ```

3. Position yourself in front of the webcam so that your face is clearly visible
4. The system will display:
   - Live webcam feed with eye landmarks highlighted
   - Current EAR value
   - Threshold value
   - "DROWSY!" warning when drowsiness is detected
5. Press 'q' to quit the application

## How It Works

1. **Face Detection**: Uses MediaPipe Face Landmarker to detect facial landmarks
2. **Eye Landmarks**: Identifies specific landmarks around the eyes
3. **EAR Calculation**: Computes the Eye Aspect Ratio using vertical and horizontal distances
4. **Drowsiness Detection**: Monitors consecutive frames where EAR is below the threshold
5. **Alarm Trigger**: Plays an audio alarm when drowsiness is detected

## Configuration

The system has two configurable parameters in `main.py`:

- `EAR_THRESHOLD`: The EAR value below which eyes are considered closed (default: 0.25)
- `CLOSED_EYE_FRAME_LIMIT`: Number of consecutive frames with closed eyes to trigger alarm (default: 20)

## Troubleshooting

- **GUI Not Available Error**: This occurs in headless environments. The detection system still works, but the visual feed is not displayed.
- **Model File Not Found**: Ensure the `face_landmarker.task` file is in the project directory.
- **Camera Not Working**: Check camera permissions and ensure no other applications are using the camera.

## Project Structure

```
DriverSleepDetector/
│
├── main.py                 # Main application logic
├── requirements.txt        # Python dependencies
├── alarm.wav              # Audio file for alarm
├── face_landmarker.task   # MediaPipe model file
├── README.md              # This file
│
└── utils/
    ├── __init__.py        # Package initialization
    ├── ear.py             # EAR calculation functions
    └── alert.py           # Alarm functionality
```

## License

This project is available for educational purposes and personal use.