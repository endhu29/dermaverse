"""Pigmentation analysis module (requires a trained artifact)."""

from ai_model.inference._artifact_module import ArtifactModule


class PigmentationAnalyzer(ArtifactModule):
    name = "pigmentation"
    artifact_name = "pigmentation.keras"
    task = "pigmentation analysis"
