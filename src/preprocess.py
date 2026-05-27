
import cv2
import os

IMG_SIZE = 128

def preprocess_image(image_path):
    image = cv2.imread(image_path)
    image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
    image = image / 255.0
    return image

if __name__ == "__main__":
    sample_path = "sample.jpg"

    if os.path.exists(sample_path):
        img = preprocess_image(sample_path)
        print("Image processed successfully.")
    else:
        print("Add a sample.jpg image to test preprocessing.")
