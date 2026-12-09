import tensorflow as tf
from tensorflow.keras import layers, models

# Dataset load
dataset = tf.keras.utils.image_dataset_from_directory(
    r"C:\Users\hp\Desktop\MDP",
    image_size=(224, 224),
    batch_size=8
)

print("Classes Found:", dataset.class_names)

# CNN Model
model = models.Sequential([

    layers.Rescaling(1./255, input_shape=(224, 224, 3)),

    layers.Conv2D(16, 3, activation='relu'),
    layers.MaxPooling2D(),

    layers.Conv2D(32, 3, activation='relu'),
    layers.MaxPooling2D(),

    layers.Conv2D(64, 3, activation='relu'),
    layers.MaxPooling2D(),

    layers.Flatten(),

    layers.Dense(128, activation='relu'),

    layers.Dense(3, activation='softmax')
])

# Compile Model
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train Model
model.fit(
    dataset,
    epochs=10
)

# Save Model in MDP folder
model.save(
    r"C:\Users\hp\Desktop\MDP\solar_panel_model.keras"
)

print("MODEL SAVED SUCCESSFULLY")