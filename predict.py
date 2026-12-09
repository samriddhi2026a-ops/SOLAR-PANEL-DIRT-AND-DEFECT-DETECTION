import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

model = tf.keras.models.load_model(
    r"C:\Users\hp\Desktop\MDP\solar_panel_model.keras"
)

file_name = input("Enter image name: ")

img_path = rf"C:\Users\hp\Desktop\MDP\{file_name}"

img = image.load_img(
    img_path,
    target_size=(224,224)
)

img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)

prediction = model.predict(img_array)

classes = ["clean", "defect", "dirt"]

result = classes[np.argmax(prediction)]

print("RESULT :", result.upper())
