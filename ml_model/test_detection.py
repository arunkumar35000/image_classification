from detect import detect_objects
from pathlib import Path


image_path = 'ml_model/test_image.jpg'

# Run Object Detection
results = detect_objects(image_path)

# Create output folder
output_dir = Path('ml_model/detection_output')
output_dir.mkdir(parents=True, exist_ok=True)

# Save detected image
output_path = output_dir / 'detected_image.jpg'

for result in results:

    # Save image with bounding boxes
    result.save(filename=str(output_path))

    # Display detected objects
    for box in result.boxes:

        class_id = int(box.cls[0])
        class_name = result.names[class_id]
        confidence = float(box.conf[0]) * 100

        print("Object:", class_name)
        print("Confidence:", round(confidence, 2), "%")
        print("--------------------")

print("Output Image Saved:", output_path)