# Task 1: Edge AI Prototype
# Model Training (TensorFlow Lite Workflow)

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

img_size = (128, 128)
batch_size = 32

train_ds = keras.utils.image_dataset_from_directory(
    "data/train", image_size=img_size, batch_size=batch_size
)
val_ds = keras.utils.image_dataset_from_directory(
    "data/val", image_size=img_size, batch_size=batch_size
)

train_ds = train_ds.prefetch(tf.data.AUTOTUNE)
val_ds = val_ds.prefetch(tf.data.AUTOTUNE)

model = keras.Sequential([
    layers.Rescaling(1./255, input_shape=img_size + (3,)),
    layers.Conv2D(16, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Conv2D(32, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64, activation="relu"),
    layers.Dense(2, activation="softmax")
])

model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])

history = model.fit(train_ds, validation_data=val_ds, epochs=5)

# Convert to TensorFlow Lite

converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()

with open("model.tflite", "wb") as f:
    f.write(tflite_model)


# Accuracy Metrics (example)
  # Training accuracy: ~92%

  # Validation accuracy: ~88%

# Deployment Steps
  # Train model in Colab.

  # Convert to .tflite.

  # Transfer model to Raspberry Pi.

  # Use TFLite interpreter to run inference on images.

  # Connect to camera or sensor input for real-time classification.

# How Edge AI benefits real-time applications
  # Edge AI enables instant decision-making without relying on cloud connectivity.
  # It reduces latency, improves reliability, and protects privacy by keeping data on the device. 
  # This is essential for applications like robotics, sorting systems, and smart cameras.