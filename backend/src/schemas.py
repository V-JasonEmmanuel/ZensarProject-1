from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class ResumeStatus:
    resume_id: str
    status: str
    progress: float = 0.0
    message: Optional[str] = None


@dataclass
class SkillEvidence:
    skill: str
    snippet: str
    score: float


@dataclass
class SkillProfile:
    canonical_skills: List[str]
    evidence: List[SkillEvidence]
    graph_json: Dict
    metrics: Dict[str, float]
    shape_label: str


@dataclass
class EvaluationResult:
    method: str
    accuracy: float
    precision: float
    recall: float
    f1: float
    confusion_matrix: List[List[int]] = field(default_factory=list)

