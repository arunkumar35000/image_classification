# Image Classification & Object Detection Web App

A Django web application that lets authenticated users upload images and automatically runs both **image classification** (TensorFlow `MobileNetV2` trained on ImageNet) and **object detection** (Ultralytics YOLO with `yolo26n.pt`), storing results and annotated bounding-box images per user.

## Features

- **User Authentication**: Registration, login, and logout using Django's built-in auth system.
- **Image Classification**: Classifies uploaded images with `MobileNetV2` (`ml_model/predict.py`) and records the top predicted class and confidence score.
- **Object Detection**: Detects objects with Ultralytics YOLO (`ml_model/detect.py`, `yolo26n.pt`), saves detected object labels/confidences as JSON, and generates an annotated bounding-box image.
- **User Dashboard**: Displays each user's uploaded images, classification results, and object detection outputs (`classifier/views.py`).

## Tech Stack

- **Backend**: Django (`image_classifier`, `classifier`)
- **Database**: MySQL (`image_classification_db` on `localhost:3307`, configured in `image_classifier/settings.py`)
- **ML / Computer Vision**: TensorFlow / Keras (`MobileNetV2`), Ultralytics YOLO, PyTorch, Pillow, NumPy

## Project Structure

```text
image_classification/
├── classifier/          # Django app (models, views, URLs, migrations)
├── image_classifier/    # Django project configuration (settings, URLs, WSGI/ASGI)
├── ml_model/            # Image classification (predict.py) and object detection (detect.py)
├── static/              # Static assets (CSS)
├── templates/           # HTML templates (home, register, login, dashboard, upload_image)
├── manage.py
└── yolo26n.pt           # YOLO model weights
```

## Setup & Running Locally

1. **Create and activate a virtual environment**
   ```powershell
   python -m venv v-env
   .\v-env\Scripts\Activate.ps1
   ```

2. **Install dependencies**
   ```powershell
   pip install django tensorflow ultralytics torch pillow numpy mysqlclient
   ```

3. **Configure MySQL**
   - Ensure a MySQL server is running on `localhost:3307` (or update `DATABASES` in `image_classifier/settings.py`).
   - Create the database `image_classification_db`.

4. **Apply migrations & start the server**
   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

## Routes

- `/` — Home
- `/register/` — User registration
- `/login/` — User login
- `/logout/` — User logout
- `/dashboard/` — User dashboard (login required)
- `/upload/` — Upload an image for classification & detection (login required)
- `/admin/` — Django admin
