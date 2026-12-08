"""Single inference entry point used by the backend analysis service."""

from ai_model.config.settings import settings
from ai_model.inference.acne import AcneDetector
from ai_model.inference.base import AnalysisOutput, ModuleResult, PENDING_MODEL
from ai_model.inference.dark_spots import DarkSpotAnalyzer
from ai_model.inference.pigmentation import PigmentationAnalyzer
from ai_model.inference.skin_type import SkinTypeClassifier
from ai_model.preprocessing.image_validation import validate_image
from ai_model.preprocessing.preprocessor import load_tensor, ImagePreprocessingError

PENDING_SUMMARY = (
    "Automated analysis is unavailable until trained model artifacts are added. "
    "Your image and any concerns you selected were saved."
)


class SkinAnalysisPipeline:
    def __init__(self) -> None:
        self.modules = [
            SkinTypeClassifier(),
            AcneDetector(),
            PigmentationAnalyzer(),
            DarkSpotAnalyzer(),
        ]

    def run(self, data: bytes, filename: str, content_type: str | None = None) -> AnalysisOutput:
        validation = validate_image(data, filename, content_type)
        if not validation.ok:
            raise ValueError(validation.error or "Invalid image.")

        try:
            tensor, quality = load_tensor(data)
        except ImagePreprocessingError as exc:
            raise ValueError(str(exc)) from exc

        results: list[ModuleResult] = [module.analyze(tensor) for module in self.modules]
        model_ready = any(result.ready for result in results)

        return AnalysisOutput(
            status="completed" if model_ready else PENDING_MODEL,
            model_status="ready" if model_ready else PENDING_MODEL,
            skin_type=None,
            summary="Automated analysis completed." if model_ready else PENDING_SUMMARY,
            modules=results,
            technical={
                "source_width": quality.width,
                "source_height": quality.height,
                "blur_variance": quality.blur_variance,
                "blurry": quality.is_blurry,
                "model_input_shape": list(tensor.shape),
                "confidence_threshold": settings.confidence_threshold,
            },
        )


pipeline = SkinAnalysisPipeline()
