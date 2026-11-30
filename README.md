# 👁️ Eye Disease Detection Using Deep Learning (CNN)

## 📌 Project Overview

Eye Disease Detection is an AI-based project that uses **Convolutional Neural Networks (CNN)** to analyse retinal fundus images and predict different eye conditions.

The system is developed using Python, TensorFlow, and Keras. It provides a simple Gradio web interface where users can upload retinal images and get predictions with confidence scores.

## 🎯 Objectives

- Detect different eye disease categories using Deep Learning.
- Analyse retinal fundus images automatically.
- Provide prediction results with confidence scores.
- Develop a simple and user-friendly web application.

## 🔬 Prediction Categories

The model predicts the following four categories:

### 1. Cataract
Clouding of the eye's natural lens, which can cause blurry or cloudy vision.

### 2. Diabetic Retinopathy
Damage to the retinal blood vessels associated with diabetes.

### 3. Glaucoma
An eye condition involving damage to the optic nerve, frequently associated with increased eye pressure.

### 4. Normal
A retinal image with no signs matching the three trained disease categories.

## 🛠️ Technologies Used

- Python
- Artificial Intelligence
- Deep Learning
- Convolutional Neural Network (CNN)
- TensorFlow
- Keras
- NumPy
- Pillow (PIL)
- Gradio

## ⚙️ Model Information

| Parameter | Details |
|---|---|
| Model Architecture | CNN |
| Framework | TensorFlow / Keras |
| Input Image Size | 224 × 224 |
| Input Format | RGB |
| Preprocessing | Image Resizing & Normalization |
| Output Classes | 4 |
| Interface | Gradio |

## 🔄 How It Works

1. Upload a retinal fundus image.
2. The image is converted into RGB format.
3. The image is resized to 224 × 224 pixels.
4. Pixel values are normalized between 0 and 1.
5. The CNN model analyses the image.
6. The system predicts the most likely category.
7. The result, confidence score, class probabilities, and inference time are displayed.

## 📂 Project Structure

```text
Eye-Disease-Detection/
│
├── app.py
├── Eye_model.keras
├── requirements.txt
└── README.md
```

## 💻 Installation & Setup

**Step 1: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2: Open the Project Folder**

```bash
cd Eye-Disease-Detection
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Application**

```bash
python app.py
```

**Step 5: Open the Application**

After running the application, open the local Gradio URL displayed in your terminal.

## ✨ Key Features

- CNN-based eye disease prediction.
- Four-category image classification.
- Automatic image preprocessing.
- Confidence score generation.
- Class-wise probability distribution.
- Disease description display.
- Inference time calculation.
- Easy-to-use Gradio interface.

## 📷 Supported Images

The model is designed for retinal fundus photographs.

**Recommended images:**
- Clear and focused retinal images.
- Colour fundus photographs.
- Properly centred retinal images.

**Unsupported image types:**
- External eye photographs.
- OCT scans.
- Medical reports.
- Blurry or low-quality images.

## ⚠️ Disclaimer

This project is developed for educational and research purposes only. It is not a certified medical device and should not be used as a replacement for professional medical diagnosis or treatment.

Always consult a qualified ophthalmologist for medical advice.

## 👨‍💻 Developer

**Mohit Kataria**

Developed using Python, TensorFlow, Keras, and Gradio.

---

⭐ If you find this project useful, consider giving the repository a star!
