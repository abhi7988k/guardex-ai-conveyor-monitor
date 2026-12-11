# AI-Based Conveyor Belt Monitoring System

## Project Overview

This project is a simulated AI-based conveyor belt monitoring system developed as part of the Guardex AI assignment.

The application simulates a factory CCTV camera monitoring a conveyor belt. It detects objects, tracks their movement, counts the number of objects passing a specific point, and estimates both individual object speed and conveyor belt speed.

Since physical CCTV footage was not available, I created a simulated conveyor environment using Python, OpenCV and NumPy.

## Features

- **Object Detection:** Detects orange objects moving on the conveyor belt.
- **Object Tracking:** Assigns unique IDs to detected objects and follows their movement.
- **Object Counting:** Counts each object when it crosses a predefined counting line.
- **Individual Object Speed:** Estimates the movement speed of each tracked object.
- **Belt Speed Estimation:** Uses optical flow to estimate conveyor belt movement.
- **Belt Status Monitoring:** Displays whether the conveyor belt is running or stopped.
- **Lighting Simulation:** Simulates different lighting conditions and camera noise.

## Technologies Used

- Python
- OpenCV
- NumPy
- Optical Flow
- Centroid-Based Object Tracking

## Project Structure

```text
guardex-conveyor-monitor/
│
├── main.py
├── simulator.py
├── detector.py
├── tracker.py
├── object_speed.py
├── belt_speed.py
├── requirements.txt
└── README.md
```

## How It Works

1. The simulator generates conveyor belt frames with moving objects.
2. The object detector identifies orange objects using HSV colour segmentation.
3. The centroid tracker assigns IDs and follows detected objects.
4. A predefined counting line is used to count objects as they pass.
5. The object speed estimator calculates the speed of individual objects.
6. The belt speed estimator uses optical flow to estimate conveyor movement.
7. The monitoring interface displays object counts, tracking IDs, speeds and belt status.

## Installation and Execution

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project directory**

```bash
cd guardex-conveyor-monitor
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python main.py
```

Press `Q` to close the monitoring window.

## Testing

The application was tested under different simulated lighting conditions, including:

- Normal lighting
- Reduced lighting
- Very low lighting

Object detection, tracking, counting and speed estimation were also tested during conveyor running and stopping cycles.

## Important Note

This project uses simulated conveyor footage rather than a physical CCTV camera or real factory footage. The implementation demonstrates the core monitoring workflow in a controlled environment.

## Future Improvements

- Integrate a real CCTV camera or recorded factory footage.
- Use deep-learning-based object detection.
- Improve tracking when objects overlap or become partially hidden.
- Calibrate speed measurements using real-world conveyor dimensions.
- Deploy the monitoring system on an edge device.

## Author

Abhishek Kumar Raj