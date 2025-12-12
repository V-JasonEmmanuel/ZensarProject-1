from typing import Dict, List, Tuple

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from .config import EMBED_MODEL, FAISS_INDEX_PATH, TOP_K_SIMILAR


class EmbeddingService:
    def __init__(self, model_name: str = EMBED_MODEL):
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.skill_to_vec: Dict[str, np.ndarray] = {}

    def encode(self, texts: List[str]) -> np.ndarray:
        return np.array(self.model.encode(texts, normalize_embeddings=True))

    def build_index(self, skills: List[str]) -> None:
        vectors = self.encode(skills)
        dim = vectors.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        self.index.add(vectors)
        faiss.write_index(self.index, str(FAISS_INDEX_PATH))
        self.skill_to_vec = dict(zip(skills, vectors))

    def load_or_build(self, skills: List[str]) -> None:
        # For prototype determinism, always rebuild for the current skill set to avoid index-size drift.
        self.build_index(skills)

    def nearest(self, query_skills: List[str], k: int = TOP_K_SIMILAR) -> Dict[str, List[Tuple[str, float]]]:
        if self.index is None:
            raise RuntimeError("FAISS index is not built")
        if not self.skill_to_vec:
            raise RuntimeError("Skill to vector mapping is empty")
        
        skill_list = list(self.skill_to_vec.keys())
        q_vectors = self.encode(query_skills)
        # Ensure k doesn't exceed the number of skills in the index
        k = min(k, len(skill_list))
        scores, idx = self.index.search(q_vectors, k)
        results: Dict[str, List[Tuple[str, float]]] = {}
        for i, skill in enumerate(query_skills):
            neighbors = []
            for j, score in zip(idx[i], scores[i]):
                if j == -1 or j >= len(skill_list):
                    continue
                neighbor_skill = skill_list[j]
                # Don't include the skill itself as a neighbor
                if neighbor_skill != skill:
                    neighbors.append((neighbor_skill, float(score)))
            results[skill] = neighbors
        return results

