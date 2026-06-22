# Face Detection using Haar Cascade

> Real-time face detection with OpenCV's built-in Haar Cascade classifier — no training required

![Python](https://img.shields.io/badge/Python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## About
This project uses OpenCV's pre-trained Haar Cascade classifier to detect human faces in images. It draws bounding boxes and circles around each detected face with no model training needed.

---

## Features
- Detects multiple faces in a single image
- Draws rectangle + circle on each detected face
- No GPU required — runs on CPU only
- No model training needed

---

## Requirements
opencv-python>=4.5.0

numpy>=1.21.0

Install:
```bash
pip install opencv-python numpy
```

---

## Project Structure
face-detection-haar/

├── detect.py          # main detection script

├── dataset/           # input images

│   └── image.jpg

├── output/            # saved results

│   └── result.jpg

└── README.md

---

## Usage
```bash
python detect.py
```

---

## How It Works
| Step | Description |
|------|-------------|
| 1. Load image | Read image using `cv2.imread()` |
| 2. Grayscale | Convert to gray for faster processing |
| 3. Detect faces | Apply `detectMultiScale()` with Haar Cascade |
| 4. Draw shapes | Rectangle + circle on each face |
| 5. Display | Show result with `cv2.imshow()` |

---

## Parameters
| Parameter | Default | Description |
|-----------|---------|-------------|
| `scaleFactor` | 1.1 | Image scale reduction per pass |
| `minNeighbors` | 5 | Higher = fewer false positives |
| `minSize` | (30, 30) | Minimum face size to detect |

---

## Core Code
```python
import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

img = cv2.imread("dataset/image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

for (x, y, w, h) in faces:
    cx, cy = x + w//2, y + h//2
    cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
    cv2.circle(img, (cx, cy), w//2, (0, 255, 0), 2)

cv2.imshow("Face Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

---

## Limitations
- Works best on frontal faces, struggles with side profiles
- May produce false positives in cluttered backgrounds
- Less accurate than deep learning models (YOLO, MTCNN)

---

## Author
Built by **Khawar Ali** 
