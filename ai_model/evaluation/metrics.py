"""Evaluation helpers for future trained models. No result values are stored here."""

from typing import Sequence

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def evaluate_predictions(y_true: Sequence[int], y_pred: Sequence[int], labels: Sequence[str]) -> dict:
    """Compute metrics from real labels/predictions supplied by a training run."""
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=range(len(labels))).tolist(),
        "report": classification_report(
            y_true, y_pred, labels=range(len(labels)), target_names=list(labels), output_dict=True
        ),
        "sample_count": int(len(y_true)),
    }
