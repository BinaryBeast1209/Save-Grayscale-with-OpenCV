import cv2
import matplotlib.pyplot as plt

img = cv2.imread("sample.jpg")

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

roi = img[50:200, 80:250]
roi_rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.title("BGR Image")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.axis('off')

plt.subplot(2, 2, 2)
plt.title("RGB Image")
plt.imshow(rgb)
plt.axis('off')

plt.subplot(2, 2, 3)
plt.title("Grayscale")
plt.imshow(gray, cmap="gray")
plt.axis('off')

plt.subplot(2, 2, 4)
plt.title("Cropped ROI")
plt.imshow(roi_rgb)
plt.axis('off')

plt.tight_layout()
plt.show()
