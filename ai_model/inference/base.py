"""Interfaces shared by all analysis modules and the inference pipeline."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

import numpy as np

PENDING_MODEL = "pending_model"


class ModelNotAvailableError(RuntimeError):
    """Raised when a model artifact is present but no loader is configured."""


@dataclass(frozen=True)
class ModuleResult:
    module: str
    status: str
    ready: bool
    confidence: float | None = None
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AnalysisOutput:
    status: str
    model_status: str
    skin_type: str | None
    summary: str
    modules: list[ModuleResult]
    technical: dict[str, Any] = field(default_factory=dict)


class AnalysisModule(ABC):
    """Integration contract for a single CNN-based analysis task."""

    name: str = "base"

    @abstractmethod
    def is_ready(self) -> bool:
        """Return True only when a trained artifact is available for this task."""

    @abstractmethod
    def analyze(self, tensor: np.ndarray) -> ModuleResult:
        """Run inference and return a result without inventing missing predictions."""
