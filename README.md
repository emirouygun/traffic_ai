# Traffic AI - Vehicle Detection and Traffic Analytics

A Python-based computer vision project for vehicle detection, tracking, counting, and traffic analysis using YOLO, OpenCV, and object tracking techniques.

## Project Overview

The main goal of this project is to develop a modular traffic analysis system that processes video streams and extracts useful traffic information.

## Features

- Vehicle detection using YOLOv8
- Real-time video processing with OpenCV
- Vehicle tracking with unique IDs
- Vehicle counting by class
- Virtual line crossing detection
- Vehicle speed estimation (under development)
- Traffic analytics (planned)

## Technologies

- Python
- YOLOv8
- Ultralytics
- OpenCV
- NumPy
- PyYAML

## Project Structure

```text
traffic-ai/
├── analytics/
├── config/
├── counting/
├── models/
├── speed/
├── tracking/
├── training/
├── utils/
├── data/
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
cd traffic-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Dataset

The project uses a vehicle detection dataset containing seven classes:

- Bicycle
- Bus
- Car
- Motorbike
- Rickshaw
- Truck
- Van

Dataset files and trained model weights are not included in this repository.

## Usage

Place your video in:

```text
data/videos/
```

Place your trained YOLO model weights in the appropriate location and configure the model path in `main.py`.

Run:

```bash
python3 main.py
```

## Development Status

This project is currently under development.

Vehicle detection and basic tracking have been implemented. Vehicle counting, line crossing detection, and speed estimation are being developed and tested.

## Future Improvements

- Improved multi-object tracking
- More reliable vehicle counting
- Camera calibration and perspective correction
- Accurate vehicle speed estimation
- Traffic density analysis
- Traffic statistics and reporting
- Final model training and evaluation
