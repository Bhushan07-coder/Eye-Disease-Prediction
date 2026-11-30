---
title: Eye Disease Detection Using Deep Learning
emoji: 👁️
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.38.0
app_file: app.py
pinned: false
license: mit
short_description: Detect cataract, glaucoma, diabetic retinopathy, and normal retinal images using a CNN model.
---

# 👁️ Eye Disease Detection Using Deep Learning (CNN)

## Project Overview
Eye Disease Detection is an AI-based project that uses a Convolutional Neural Network (CNN) to analyse retinal fundus images and predict four categories.

The application is developed using Python, TensorFlow, Keras, and Gradio. Users can upload retinal images and receive predictions with confidence scores.

## Prediction Categories
1. Cataract
2. Diabetic Retinopathy
3. Glaucoma
4. Normal

## Technologies Used
- Python
- Artificial Intelligence
- Deep Learning
- Convolutional Neural Network (CNN)
- TensorFlow and Keras
- NumPy
- Pillow (PIL)
- Gradio

## Model Information

| Parameter | Details |
|---|---|
| Architecture | CNN |
| Framework | TensorFlow / Keras |
| Input Size | 224 × 224 |
| Input Format | RGB |
| Preprocessing | Resizing and Normalization |
| Output Classes | 4 |
| Interface | Gradio |

## How It Works
1. Upload a retinal fundus image.
2. Convert the image into RGB format.
3. Resize it to 224 × 224 pixels.
4. Normalize pixel values between 0 and 1.
5. Process the image using the CNN model.
6. Display the predicted category and confidence scores.

## Key Features
- CNN-based eye disease prediction.
- Four-category image classification.
- Automatic image preprocessing.
- Confidence score generation.
- Class-wise probability distribution.
- Disease description.
- Inference time calculation.
- User-friendly Gradio interface.

## Supported Images
The model is designed for retinal fundus photographs.

**Recommended:** Clear, focused, colour retinal fundus images.

**Not supported:** OCT scans, external eye photographs, medical reports, and blurry images.

## Installation and Setup

```bash
git clone https://github.com/Bhushan07-coder/Eye-Disease-Prediction.git
cd Eye-Disease-Prediction
pip install -r requirements.txt
python app.py
```

Open the local Gradio URL displayed in the terminal.

## Disclaimer
This project is developed for educational and research purposes only. It is not a certified medical device and should not replace professional medical diagnosis or treatment. Always consult a qualified ophthalmologist.

## Developer
**Mohit Kataria**

Developed using Python, TensorFlow, Keras, and Gradio.

⭐ If you find this project useful, consider giving the repository a star!