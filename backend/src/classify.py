from typing import Dict

import numpy as np

from .config import BREADTH_ENTROPY_I, BREADTH_ENTROPY_T, DEPTH_Z_PI, DEPTH_Z_T


def summarize_depth_metrics(metrics: Dict[str, float]) -> float:
    # Use max centrality as a proxy for depth
    return metrics.get("max_centrality", 0.0)


def shape_label(metrics: Dict[str, float], breadth_entropy: float, top_peaks: int = 1) -> str:
    depth = summarize_depth_metrics(metrics)
    depth_z = (depth - 0.5) / 0.1  # heuristic normalization

    if top_peaks >= 2 and depth_z > DEPTH_Z_PI:
        return "Pi"

    if depth_z > DEPTH_Z_T and breadth_entropy >= BREADTH_ENTROPY_T:
        return "T"

    if breadth_entropy <= BREADTH_ENTROPY_I:
        return "I"

    return "T"


def detect_peaks(metrics: Dict[str, float]) -> int:
    # Simple placeholder: more than one high centrality signal counted as two peaks
    # In practice, inspect distribution of centrality; here assume one.
    return 1

