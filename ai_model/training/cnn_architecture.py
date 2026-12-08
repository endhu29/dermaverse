"""CNN architecture for future skin-image classification training.

TensorFlow is imported lazily so importing this module does not load the ML runtime.
"""

from typing import Any


def build_cnn(
    input_shape: tuple[int, int, int] = (224, 224, 3),
    num_classes: int = 2,
    learning_rate: float = 0.0001,
    name: str = "dermaverse_cnn",
) -> Any:
    """Return a compiled Keras CNN. No weights are loaded or trained here."""
    try:
        from tensorflow import keras
    except ImportError as exc:
        raise RuntimeError("TensorFlow is required to build the CNN architecture.") from exc

    inputs = keras.Input(shape=input_shape, name="skin_image")

    x = keras.layers.Rescaling(1.0 / 255.0)(inputs)
    x = keras.layers.Conv2D(32, 3, padding="same", activation="relu")(x)
    x = keras.layers.BatchNormalization()(x)
    x = keras.layers.MaxPooling2D()(x)

    x = keras.layers.Conv2D(64, 3, padding="same", activation="relu")(x)
    x = keras.layers.BatchNormalization()(x)
    x = keras.layers.MaxPooling2D()(x)

    x = keras.layers.Conv2D(128, 3, padding="same", activation="relu")(x)
    x = keras.layers.BatchNormalization()(x)
    x = keras.layers.MaxPooling2D()(x)

    x = keras.layers.Conv2D(256, 3, padding="same", activation="relu")(x)
    x = keras.layers.GlobalAveragePooling2D()(x)
    x = keras.layers.Dropout(0.4)(x)
    x = keras.layers.Dense(128, activation="relu")(x)
    x = keras.layers.Dropout(0.2)(x)

    activation = "softmax" if num_classes > 1 else "sigmoid"
    units = num_classes if num_classes > 1 else 1
    outputs = keras.layers.Dense(units, activation=activation, name="prediction")(x)

    model = keras.Model(inputs=inputs, outputs=outputs, name=name)
    loss = "categorical_crossentropy" if num_classes > 1 else "binary_crossentropy"
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
        loss=loss,
        metrics=["accuracy"],
    )
    return model
