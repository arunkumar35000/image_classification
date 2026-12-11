import tensorflow as tf

from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import (
    preprocess_input,
    decode_predictions
)
from tensorflow.keras.preprocessing import image

import numpy as np


# Load Pre-trained Model
model = MobileNetV2(
    weights='imagenet',
    include_top=True
)

 
def predict_image(image_path):

    # Load image
    img = image.load_img(
        image_path,
        target_size=(224, 224)
    )

    # Convert image into array
    img_array = image.img_to_array(img)

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)

    # Preprocess image
    img_array = preprocess_input(img_array)

    # Predict
    predictions = model.predict(img_array, verbose=0)

    # Decode predictions
    results = decode_predictions(
        predictions,
        top=3
    )[0]

    return results 