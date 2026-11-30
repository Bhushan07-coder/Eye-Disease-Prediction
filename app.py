import os
import time
import numpy as np
import gradio as gr
from PIL import Image
import tensorflow as tf

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
MODEL_PATH = os.environ.get("MODEL_PATH", "Eye_model.keras")

model = None

def get_model():
    global model
    if model is None:
        print("Loading model...")
        model = tf.keras.models.load_model(MODEL_PATH)
        print("Model loaded!")
    return model

IMG_SIZE = (224, 224)

CLASS_NAMES = [
    "cataract",
    "diabetic_retinopathy",
    "glaucoma",
    "normal",
]

CLASS_INFO = {
    "cataract": "Clouding of the eye's natural lens, often associated with aging.",
    "diabetic_retinopathy": "Damage to retinal blood vessels linked to diabetes.",
    "glaucoma": "Optic nerve damage, frequently related to elevated eye pressure.",
    "normal": "No signs matching the three trained disease categories.",
}

# ---------------------------------------------------------------------------
# Load Model
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# Image Preprocessing
# ---------------------------------------------------------------------------

def preprocess_image(image):
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    image = np.array(image, dtype=np.float32)
    image = image / 255.0
    image = np.expand_dims(image, axis=0)

    return image

# ---------------------------------------------------------------------------
# Prediction Function
# ---------------------------------------------------------------------------

def predict(image):

    if image is None:
        return "Please upload an image.", {}, "", ""

    start = time.time()

    batch = preprocess_image(image)

    model = get_model()
    predictions = model.predict(batch, verbose=0)[0]
    print("Prediction Scores:", predictions)
    print("Class-wise Results:", dict(zip(CLASS_NAMES, predictions)))
    print("All Predictions:", dict(zip(CLASS_NAMES, predictions)))
    probabilities = {
        CLASS_NAMES[i]: float(predictions[i])
        for i in range(len(CLASS_NAMES))
    }

    idx = np.argmax(predictions)

    predicted_class = CLASS_NAMES[idx]
    confidence = float(predictions[idx])

    elapsed = (time.time() - start) * 1000

    result = f"### Prediction: **{predicted_class.replace('_',' ').title()}**"

    confidence_text = f"Confidence: **{confidence*100:.2f}%**"

    description = CLASS_INFO[predicted_class]

    inference = f"Inference Time: **{elapsed:.1f} ms**"

    return result, probabilities, description, f"{confidence_text}\n\n{inference}"

# ---------------------------------------------------------------------------
# Gradio Interface
# ---------------------------------------------------------------------------

demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil"),
    outputs=[
        gr.Markdown(label="Prediction"),
        gr.Label(label="Probabilities"),
        gr.Textbox(label="Description"),
        gr.Markdown(label="Details"),
    ],
    title="👁️ Eye Disease Detection",
    description="""
Upload a retinal eye image to classify it into one of four categories:

- Cataract
- Diabetic Retinopathy
- Glaucoma
- Normal

⚠️ This model is for educational purposes only and is **not** a medical diagnosis.
""",
)

if __name__ == "__main__":
    demo.launch()