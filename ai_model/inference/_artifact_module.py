"""Shared behaviour for modules waiting on trained model artifacts."""

import numpy as np

from ai_model.config.settings import settings
from ai_model.inference.base import AnalysisModule, ModelNotAvailableError, ModuleResult, PENDING_MODEL


class ArtifactModule(AnalysisModule):
    """A module whose predictions depend on a trained artifact on disk."""

    artifact_name = "model.keras"
    task = "analysis"

    @property
    def artifact_path(self):
        return settings.model_path / self.artifact_name

    def is_ready(self) -> bool:
        return self.artifact_path.is_file()

    def analyze(self, tensor: np.ndarray) -> ModuleResult:
        if not self.is_ready():
            return ModuleResult(
                module=self.name,
                status=PENDING_MODEL,
                ready=False,
                details={
                    "reason": f"No trained {self.task} artifact is available.",
                    "expected_path": str(self.artifact_path),
                },
            )
        raise ModelNotAvailableError(
            f"A {self.task} artifact was found at {self.artifact_path}, "
            "but no inference loader has been configured for it yet."
        )
