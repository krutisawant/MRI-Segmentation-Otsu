# MRI Brain Tumor Segmentation using Otsu Thresholding

This project demonstrates basic **medical image segmentation** using the **Otsu thresholding** technique on MRI brain images.  
It is suitable for:
- Biomedical engineering students  
- Beginners in medical image analysis  
- Anyone exploring healthcare AI & imaging  

---

## Project Overview

Medical imaging plays a crucial role in diagnosing brain tumors.  
Segmentation helps isolate regions of interest (ROI), such as tumors or lesions.

This project performs:

1. **Image loading (MRI scan)**
2. **Noise reduction using Gaussian Blur**
3. **Segmentation using Otsu’s thresholding**
4. **Visualization and output saving**

---

## Methods Used

### **1. Preprocessing**
- Grayscale conversion  
- Gaussian blur to reduce noise  
- Histogram analysis (automatically done by Otsu)

### **2. Otsu Thresholding**
Otsu’s method automatically finds the optimal threshold by minimizing intra-class intensity variance.

This converts the MRI into a binary segmented mask.

---

## Output Examples

### Original MRI
*(saved as `results/original_image.png`)*

### Segmented Output (Tumor Region Highlighted)
*(saved as `results/segmented_image.png`)*

### Comparison Plot
*(saved as `results/comparison_plot.png`)*

---

## 📂 Project Structure

