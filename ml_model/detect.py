from ultralytics import YOLO
import torch

device = 0 if torch.cuda.is_available() else 'cpu'

model = YOLO('yolo26n.pt')

def detect_objects(image_path):
    results = model.predict(
        source=image_path,
        conf=0.25,
        imgsz=640,
        device=device,
        save=False
    )

    return results