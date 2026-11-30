---
title: Eye Disease Detection using Deep Learning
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

# 👁️ Eye Disease Detection using Deep Learning

Welcome to the **Eye Disease Detection** application! This project uses a **Convolutional Neural Network (CNN)** built with **TensorFlow/Keras** to classify retinal fundus images into one of four categories:

- 🟡 Cataract
- 🔴 Diabetic Retinopathy
- 🟢 Glaucoma
- 🔵 Normal

Simply upload a retinal fundus image, and the model will predict the most likely class along with confidence scores.

---

## 🚀 How to Use

1. Upload a **retinal fundus image**.
2. Click **Predict**.
3. View:
   - Predicted disease
   - Confidence score
   - Probability distribution
   - Disease description
   - Inference time

---

## 📷 Supported Images

This model was trained **only on retinal fundus photographs**.

For the most reliable predictions, upload images that are:

- ✅ Color retinal fundus photographs
- ✅ Clear and well focused
- ✅ Centered on the retina

Please avoid:

- ❌ External eye photographs
- ❌ OCT scans
- ❌ Medical reports
- ❌ Blurry or low-quality images

Using unsupported image types may lead to unreliable predictions.

---

## 🧠 Model Information

**Framework:** TensorFlow / Keras

**Input Size:** 224 × 224 pixels

**Preprocessing:**
- Convert image to RGB
- Resize to 224 × 224
- Normalize pixel values to the range **[0,1]**

**Output Classes:**

| Class | Description |
|-------|-------------|
| Cataract | Clouding of the eye's natural lens |
| Diabetic Retinopathy | Damage to retinal blood vessels caused by diabetes |
| Glaucoma | Damage to the optic nerve, often associated with increased eye pressure |
| Normal | Healthy retinal fundus image |

---

## ⚠️ Disclaimer

This application is intended **for educational and research purposes only**.

It is **not** a medical device and should **not** be used as a substitute for professional medical diagnosis or treatment. Always consult a qualified ophthalmologist for medical advice.

---

## 👨‍💻 Developed by

**Mohit Kataria**

Built with ❤️ using TensorFlow, Keras, and Gradio.