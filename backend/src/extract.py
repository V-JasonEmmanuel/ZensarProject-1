import re
from collections import Counter
from typing import Dict, List, Tuple

import pandas as pd

from .config import SKILL_SEED
from .utils import load_json, window


def load_seed_skills() -> List[str]:
    seed = load_json(SKILL_SEED, default=[])
    if isinstance(seed, dict):
        return seed.get("skills", [])
    return seed


def normalize_text(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9+\-#\s]", " ", text.lower())


def extract_skills(text: str) -> Tuple[List[str], Dict[str, List[str]]]:
    """
    Lightweight skill extraction using canonical seed matches and n-grams.
    Returns (canonical skills, evidence snippets per skill).
    """
    canonical = load_seed_skills()
    norm_text = normalize_text(text)
    tokens = norm_text.split()
    ngrams = list(tokens) + list(window(tokens, 2)) + list(window(tokens, 3))

    evidence: Dict[str, List[str]] = {s: [] for s in canonical}
    found: List[str] = []
    for ng in ngrams:
        for skill in canonical:
            if skill.lower() in ng:
                found.append(skill)
                snippet = " ".join(text.split())[:240]
                if len(evidence[skill]) < 3:
                    evidence[skill].append(snippet)

    top_counts = Counter(found).most_common()
    deduped = [s for s, _ in top_counts]
    return deduped, evidence


def keyword_baseline(text: str) -> List[str]:
    canonical = load_seed_skills()
    norm_text = normalize_text(text)
    matches = [s for s in canonical if s.lower() in norm_text]
    return matches

