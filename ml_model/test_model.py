from predict import predict_image

image_path = "ml_model/test_image.jpg"

results = predict_image(image_path)

print("\nImage Classification Results:")

for result in results:

    class_id, class_name, confidence = result

    print("Category:", class_name)
    print("Confidence:", round(confidence * 100, 2), "%")
    print("------------------------")