# 📷 Image Processing Desktop App

A comprehensive desktop application for image processing, built with **Python**, **OpenCV**, and **Tkinter**. This project allows users to perform various operations (filters, transforms, morphology) on images with a side-by-side "Original vs. Processed" real-time view.

Developed for **COMP 4360 - Digital Image Processing** Midterm Project.

---

## 🚀 Features

The application implements a **Tabbed Interface** for better user experience, organizing features into the following categories:

### 🔹 Basics
* **File Operations:** Open and Save images.
* **Transformations:** Grayscale conversion, Flip (Horizontal/Vertical), 90° Rotation.

### 🔹 Affine Transforms
* **Rotate:** Custom angle rotation with dynamic input.
* **Scale:** Resize image (X and Y axis independently).
* **Translate:** Shift image on X and Y axis.
* **Shear:** Apply shear mapping.

### 🔹 Intensity Operations
* **Negative:** Invert image colors.
* **Contrast Stretching:** Normalization to 0-255 range.
* **Gamma Correction:** Adjustable gamma via slider (Implemented using LUT for performance).

### 🔹 Spatial Filters & Edges
* **Filters:** Mean, Gaussian, Median.
* **Edge Detection:** Laplacian, Sobel (X/Y).
* *Note: Kernel sizes are user-adjustable via spinbox.*

### 🔹 Morphology
* **Binary:** Otsu Thresholding.
* **Operations:** Erode, Dilate, Open, Close.
* *Note: Morphological kernel sizes are user-adjustable.*

### 🔹 Histogram
* **View:** Display RGB or Grayscale histogram using Matplotlib.
* **Equalization:** Histogram Equalization (Handles color images via YCrCb conversion).

---

## 🧠 Technical Highlights

While developing this project, specific attention was paid to the logic behind image processing algorithms:

* **Histogram Equalization on Color Images:** Standard `cv2.equalizeHist` works on grayscale. For color images, I converted the image to **YCrCb** color space, equalized only the **Y (Luminance)** channel, and converted it back. This preserves the color balance while improving contrast.
* **Gamma Correction Optimization:** Instead of calculating `pixel^gamma` for every single pixel (which is slow), I used a **Look-Up Table (LUT)** approach. The values are pre-calculated for 0-255, significantly boosting performance.
* **Robust Kernel Handling:** OpenCV requires odd numbers (3, 5, 7...) for Gaussian and Median filter kernels. The application includes a logic check that automatically rounds any user-inputted even number to the nearest odd number to prevent crashes.

---

## 🛠️ Technologies Used

* ![Python](https://img.shields.io/badge/Python-3.x-blue)
* ![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
* ![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
* ![Matplotlib](https://img.shields.io/badge/Plotting-Matplotlib-red)

---

## 📦 How to Run

### Option 1: Run the Executable (Windows)
You can run the application without installing Python:
1.  Go to the `dist/` folder in this repository.
2.  Download and run **`DIP_Midterm.exe`**.

---
