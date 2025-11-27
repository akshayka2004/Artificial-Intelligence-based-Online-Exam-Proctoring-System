w# AI-Based Online Exam Proctoring System

An advanced proctoring system designed to maintain the integrity of online exams using Computer Vision and AI. It monitors test-takers in real-time for suspicious behavior including looking away, multiple faces, yawning, and using unauthorized objects.

## Key Features

* **Face Detection**: Uses **OpenCV Facemark (LBF)** for lightweight, 68-point landmark detection (No heavy `dlib` dependency).
* **Behavior Monitoring**:

  * **Blink Detection**: Tracks eye aspect ratio.
  * **Gaze Tracking**: Detects if the user is looking left/right/up/down.
  * **Mouth Tracking**: Detects yawning or talking.
  * **Head Pose Estimation**: Tracks head orientation.
* **Object Detection**: Uses **YOLOv3-tiny** to detect unauthorized objects (e.g., cell phones).
* **Audio Detection**: Monitors for loud noises using non-blocking audio analysis.
* **Security**:

  * **Anti-Screenshot**: Full-screen blackout overlay on focus loss (Tab switch, Snipping Tool) or PrintScreen.
  * **Clipboard Clearing**: Clears clipboard on prohibited key presses.
* **Activity Logging**: Records all suspicious events to `activity.txt`.

## Prerequisites

* Python 3.x
* Webcam
* Microphone
* Git (if cloning from a remote repository)

---

## Installation

### 1. Get the Project

#### Option A – Clone the repository (recommended)

```bash
# Replace the URL with your actual repo URL
git clone https://github.com/your-username/online-exam-proctoring.git

cd online-exam-proctoring
```

#### Option B – Extract from ZIP

1. Download and extract the ZIP.
2. Open a terminal in the extracted folder or:

```bash
cd path/to/your/extracted/folder
```

---

### 2. (Optional but Recommended) Create and Activate a Virtual Environment

**On Windows (CMD/PowerShell):**

```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

You should now see `(venv)` before your terminal prompt.

---

### 3. Install Dependencies

From inside the project directory:

```bash
# Windows
pip install -r requirements.txt

# macOS / Linux (if you use python3)
pip3 install -r requirements.txt
```

This installs:

* `opencv-python`
* `opencv-contrib-python`
* `numpy`
* `pyaudio`
* `flask`
* `flask-cors`
* `imutils`
  …and any other listed dependencies.

If you get a permission error, you can try:

```bash
pip install --user -r requirements.txt
```

---

### 4. Download Models

#### 4.1 Download `lbfmodel.yaml` (Face Landmark Model)

From the project root:

**Using `curl` (macOS/Linux/Windows with curl):**

```bash
curl -L -o lbfmodel.yaml https://github.com/kurnianggoro/GSOC2017/raw/master/data/lbfmodel.yaml
```

**Using `wget` (macOS/Linux):**

```bash
wget -O lbfmodel.yaml https://github.com/kurnianggoro/GSOC2017/raw/master/data/lbfmodel.yaml
```

Make sure `lbfmodel.yaml` is in the **project root** (same folder as `server.py`).

#### 4.2 Ensure YOLO Weights Are in Place

1. Create the directory (if it doesn’t exist):

```bash
mkdir -p object_detection_model/weights
```

2. Move or copy your YOLO weights (e.g. `yolov3-tiny.weights`) into that folder:

```bash
# Example: if the file is in Downloads
mv ~/Downloads/yolov3-tiny.weights object_detection_model/weights/
```

On Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path object_detection_model\weights

# Example: move from Downloads
Move-Item "$Env:USERPROFILE\Downloads\yolov3-tiny.weights" object_detection_model\weights\
```

Make sure the filenames in this folder match what your code expects.

---

## How to Run

### 1. Start the Server

From the project root:

**On Windows (CMD/PowerShell):**

```bash
# If using venv, ensure it's activated first
# venv\Scripts\activate

python server.py
```

**On macOS / Linux:**

```bash
# If using venv, ensure it's activated first
# source venv/bin/activate

python3 server.py
```

If you want to see any debug output, you can also do:

```bash
set FLASK_ENV=development   # Windows CMD
$env:FLASK_ENV="development" # Windows PowerShell
export FLASK_ENV=development # macOS/Linux
```

…and then run `python server.py` again.

---

### 2. Access the Application

Once the server is running, open your browser and go to:

```text
http://127.0.0.1:5000/
```

You can also open it from the terminal:

* **Windows (CMD/PowerShell):**

  ```bash
  start http://127.0.0.1:5000/
  ```

* **macOS:**

  ```bash
  open http://127.0.0.1:5000/
  ```

* **Linux (GNOME/KDE etc.):**

  ```bash
  xdg-open http://127.0.0.1:5000/
  ```

---

### 3. Usage

1. **Sign Up**:
   Use the web UI to create a new account.

2. **Login**:
   Enter your credentials to log in.

3. **Start Quiz**:
   Click **“Start Quiz”** to begin the exam.

4. **Permissions**:
   When the browser asks:

   * Click **Allow** for **camera**.
   * Click **Allow** for **microphone**.

No extra terminal commands are needed for these steps; they’re handled inside the browser.

---

## Troubleshooting

### Camera Error

* Make sure no other applications are using the webcam (Zoom, Meet, Teams, etc.).
* Close them and restart the server:

```bash
# Stop the server with Ctrl + C, then:
python server.py      # or python3 server.py
```

### Audio / PyAudio Installation Error

If `pyaudio` fails when installing `requirements.txt`:

**Windows (using pipwin):**

```bash
pip install pipwin
pipwin install pyaudio
```

Then re-run:

```bash
pip install -r requirements.txt
```

**macOS / Linux:**
You may need PortAudio dev packages before installing PyAudio, for example:

* macOS (Homebrew):

  ```bash
  brew install portaudio
  pip install pyaudio
  ```

* Ubuntu/Debian:

  ```bash
  sudo apt-get update
  sudo apt-get install portaudio19-dev
  pip3 install pyaudio
  ```

---

### Black Screen / Focus Loss

If the screen goes black with a warning, it means:

* You switched tabs.
* You tried to take a screenshot.
* The window lost focus.

To continue:

1. Return to the exam tab.
2. Click **“Resume”** (in the UI).
   No additional terminal command is needed here.

---

## Technology Stack

* **Backend**: Flask (Python)
* **Computer Vision**: OpenCV (Facemark, DNN module for YOLO)
* **Database**: SQLite
* **Frontend**: HTML, CSS, JavaScript

---

