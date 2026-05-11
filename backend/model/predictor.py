import tensorflow as tf 
import numpy as np

MODEL_PATH = "model/model_paru (1).h5" 
model = tf.keras.models.load_model(MODEL_PATH)

CLASS_NAMES = ["Normal", "Pneumonia", "Tuberculosis"]

def predict(image_array: np.ndarray): 
    predictions = model.predict(image_array) 
    confidence = float(np.max(predictions)) 
    class_index = int(np.argmax(predictions)) 
    label = CLASS_NAMES[class_index]
    
    return { 
        "label": label, "confidence": 
        round(confidence, 4) 
        }