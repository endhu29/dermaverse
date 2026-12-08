"""OpenCV image decoding, resizing, normalisation and technical quality checks."""

from dataclasses import dataclass

import cv2
import numpy as np

from ai_model.config.settings import settings


class ImagePreprocessingError(ValueError):
    """Raised when an image cannot be decoded for model input."""


@dataclass(frozen=True)
class ImageQuality:
    width: int
    height: int
    blur_variance: float

    @property
    def is_blurry(self) -> bool:
        return self.blur_variance < 25.0


def decode_image(data: bytes) -> np.ndarray:
    array = np.frombuffer(data, dtype=np.uint8)
    image = cv2.imdecode(array, cv2.IMREAD_COLOR)
    if image is None:
        raise ImagePreprocessingError("Unable to decode image data.")
    return image


def resize_and_normalise(image: np.ndarray) -> np.ndarray:
    """Return a batched RGB float32 tensor normalised to [0, 1]."""
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(rgb, (settings.input_size, settings.input_size), interpolation=cv2.INTER_AREA)
    tensor = resized.astype(np.float32) / 255.0
    return np.expand_dims(tensor, axis=0)


def image_quality(image: np.ndarray) -> ImageQuality:
    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.Laplacian(grey, cv2.CV_64F).var()
    height, width = image.shape[:2]
    return ImageQuality(width=width, height=height, blur_variance=round(float(blur), 2))


def load_tensor(data: bytes) -> tuple[np.ndarray, ImageQuality]:
    image = decode_image(data)
    return resize_and_normalise(image), image_quality(image)
