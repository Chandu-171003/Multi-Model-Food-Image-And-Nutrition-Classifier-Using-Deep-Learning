import tensorflow as tf
import numpy as np
import json
from tensorflow.keras.preprocessing import image

IMG_SIZE = 256

# Load Models
vgg_model = tf.keras.models.load_model("C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Models\\N_VGG16_Model.keras")
resnet_model = tf.keras.models.load_model("C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Models\\N_ResNet50_Model.keras")
cnn_model = tf.keras.models.load_model("C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Models\\N_Custom_CNN_Model.keras")

# Load Class Indices
with open("custom_cnn_class_indices.json", "r") as f:
    class_indices = json.load(f)

class_labels = {v: k for k, v in class_indices.items()}

# Load Nutrition Data
with open("food_nutrition_data.json", "r") as f:
    nutrition_data = json.load(f)


def preprocess_image(img_path):
    img = image.load_img(img_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0
    return img_array


def get_prediction(model, img_array):
    prediction = model.predict(img_array)
    predicted_class = class_labels[np.argmax(prediction)]
    confidence = float(np.max(prediction) * 100)
    return predicted_class, confidence

def classify_health(nutrition):
    if not nutrition:
        return "Unknown"

    calories = nutrition.get("calories", 0)
    fat = nutrition.get("fat_g", 0)
    fiber = nutrition.get("fiber_g", 0)

    if calories <= 250 and fat <= 10 and fiber >= 3:
        return "Healthy"

    elif calories > 300 or fat > 15:
        return "Unhealthy"

    else:
        return "Moderate"



def predict_best_model(img_path):
    img_array = preprocess_image(img_path)

    vgg_pred, vgg_conf = get_prediction(vgg_model, img_array)
    resnet_pred, resnet_conf = get_prediction(resnet_model, img_array)
    cnn_pred, cnn_conf = get_prediction(cnn_model, img_array)

    # Choose Best Model
    results = {
        "VGG16": (vgg_pred, vgg_conf),
        "ResNet50": (resnet_pred, resnet_conf),
        "Custom CNN": (cnn_pred, cnn_conf)
    }

    best_model = max(results, key=lambda x: results[x][1])
    best_class, best_conf = results[best_model]

    # Get Nutrition
    nutrition = nutrition_data.get(best_class, {})
    health_status = classify_health(nutrition)

    return results, best_model, best_class, best_conf, nutrition, health_status