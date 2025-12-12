from typing import List, Tuple

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score

from .schemas import EvaluationResult


def compute_scores(y_true: List[str], y_pred: List[str], method: str) -> EvaluationResult:
    labels = sorted(list(set(y_true + y_pred)))
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, average="macro", zero_division=0)
    rec = recall_score(y_true, y_pred, average="macro", zero_division=0)
    f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=labels).tolist()
    return EvaluationResult(method=method, accuracy=float(acc), precision=float(prec), recall=float(rec), f1=float(f1), confusion_matrix=cm)


def keyword_vs_graph(y_true: List[str], keyword_pred: List[str], graph_pred: List[str]) -> Tuple[EvaluationResult, EvaluationResult]:
    kw = compute_scores(y_true, keyword_pred, method="keyword_baseline")
    gr = compute_scores(y_true, graph_pred, method="graph_usg")
    return kw, gr

