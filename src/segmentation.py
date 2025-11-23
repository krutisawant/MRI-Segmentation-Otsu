import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# -----------------------------
# Load Image
# -----------------------------
img_path = "../data/mri_sample.png"
img = cv2.imread(img_path, 0)

if img is None:
    raise FileNotFoundError("Image not found. Place 'mri_sample.png' inside the data/ folder.")

# -----------------------------
# Preprocessing
# -----------------------------
# Apply Gaussian Blur to reduce noise
blurred = cv2.GaussianBlur(img, (5, 5), 0)

# -----------------------------
# Otsu Thresholding
# -----------------------------
threshold_value, segmented = cv2.threshold(
    blurred,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

print("Otsu Threshold Value:", threshold_value)

# -----------------------------
# Save Results
# -----------------------------
os.makedirs("../results", exist_ok=True)

cv2.imwrite("../results/original_image.png", img)
cv2.imwrite("../results/segmented_image.png", segmented)

# Save comparison plot
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.title("Original MRI")
plt.imshow(img, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title("Segmented Image (Otsu)")
plt.imshow(segmented, cmap='gray')
plt.axis('off')

plt.savefig("../results/comparison_plot.png", dpi=300)
plt.show()
