"""Dark spot analysis module (requires a trained artifact)."""

from ai_model.inference._artifact_module import ArtifactModule


class DarkSpotAnalyzer(ArtifactModule):
    name = "dark_spots"
    artifact_name = "dark_spots.keras"
    task = "dark spot analysis"
