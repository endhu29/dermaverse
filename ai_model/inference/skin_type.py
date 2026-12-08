"""Skin type classification module (requires a trained artifact)."""

from ai_model.inference._artifact_module import ArtifactModule


class SkinTypeClassifier(ArtifactModule):
    name = "skin_type"
    artifact_name = "skin_type.keras"
    task = "skin type classification"
