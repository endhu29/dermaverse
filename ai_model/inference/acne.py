"""Acne detection module (requires a trained artifact)."""

from ai_model.inference._artifact_module import ArtifactModule


class AcneDetector(ArtifactModule):
    name = "acne"
    artifact_name = "acne.keras"
    task = "acne detection"
