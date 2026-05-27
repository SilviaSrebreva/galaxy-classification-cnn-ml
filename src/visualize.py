
import matplotlib.pyplot as plt
import cv2

image_path = "sample.jpg"

image = cv2.imread(image_path)
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

plt.imshow(image)
plt.title("Galaxy Image")
plt.axis("off")
plt.show()
