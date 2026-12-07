# ESP32-CAM Day/Night Detector

Day/night detection and light level estimation using an ESP32-CAM MJPEG stream and OpenCV.

## Features
- Live video from the ESP32-CAM (MJPEG stream)
- Automatic **DAY / NIGHT** detection based on frame brightness
- Approximate light level estimation in lux
- **Configurable thresholds**: you choose the brightness values at which it is considered day or night
- Saves a snapshot (`zi.jpg` / `noapte.jpg`) when the state changes

## Setup
```bash
pip install -r requirements.txt
```

Set your stream URL in the script:
```python
STREAM_URL = "http://<ESP_IP>:81/stream"
```

## Configuration
You can set the brightness values (0-255) that decide when it is day or night:

```python
ZI = 90       # brightness above this value -> DAY
NOAPTE = 60   # brightness below this value -> NIGHT
```

- Brightness **> ZI** → state becomes `ZI` (day)
- Brightness **< NOAPTE** → state becomes `NOAPTE` (night)
- Between the two values the previous state is kept (this avoids flickering at dawn/dusk)

Adjust them depending on your camera and the place where it is installed.

## Run
```bash
python main.py
```

Press `q` to quit.

## Requirements
- Python 3.8+
- ESP32-CAM with the CameraWebServer firmware
- `opencv-python`, `numpy`
