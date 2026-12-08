"""AI module tests: validation, preprocessing and honest pending behaviour."""

from io import BytesIO

from PIL import Image

from ai_model.inference.pipeline import SkinAnalysisPipeline
from ai_model.preprocessing import validate_image
from ai_model.training.cnn_architecture import build_cnn


def make_image(width: int = 220, height: int = 220) -> bytes:
    buffer = BytesIO()
    Image.new("RGB", (width, height), (240, 235, 225)).save(buffer, format="JPEG")
    return buffer.getvalue()


def test_validation_rejects_bad_extension():
    result = validate_image(make_image(), "face.txt", "image/jpeg")
    assert not result.ok
    assert "Unsupported file type" in result.error


def test_validation_accepts_valid_image():
    result = validate_image(make_image(), "face.jpg", "image/jpeg")
    assert result.ok
    assert result.width == 220


def test_validation_rejects_tiny_image():
    result = validate_image(make_image(50, 50), "face.jpg", "image/jpeg")
    assert not result.ok
    assert "too small" in result.error


def test_pipeline_reports_pending_without_inventing_predictions():
    output = SkinAnalysisPipeline().run(make_image(), "face.jpg", "image/jpeg")

    assert output.status == "pending_model"
    assert output.model_status == "pending_model"
    assert output.skin_type is None
    assert "unavailable" in output.summary.lower()
    assert all(not module.ready for module in output.modules)
    assert all(module.confidence is None for module in output.modules)
    assert output.technical["model_input_shape"] == [1, 224, 224, 3]


def test_cnn_builder_is_available_without_importing_tensorflow_at_module_load():
    assert callable(build_cnn)
