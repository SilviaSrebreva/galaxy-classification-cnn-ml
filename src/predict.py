
import cv2
import numpy as np
from tensorflow.keras.models import load_model

IMG_SIZE = 128

classes = ['elliptical', 'irregular', 'spiral']

model = load_model("models/galaxy_classifier.h5")

image_path = "sample.jpg"

image = cv2.imread(image_path)
image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
image = image / 255.0
image = np.expand_dims(image, axis=0)

prediction = model.predict(image)

predicted_class = classes[np.argmax(prediction)]

print(f"Predicted galaxy type: {predicted_class}")
