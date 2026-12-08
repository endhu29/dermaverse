"""Inference interfaces and the shared analysis pipeline."""

from ai_model.inference.base import AnalysisModule, AnalysisOutput, ModuleResult, PENDING_MODEL
from ai_model.inference.pipeline import SkinAnalysisPipeline, pipeline

__all__ = [
    "AnalysisModule",
    "AnalysisOutput",
    "ModuleResult",
    "PENDING_MODEL",
    "SkinAnalysisPipeline",
    "pipeline",
]
