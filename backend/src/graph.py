import itertools
from collections import defaultdict
from typing import Dict, List, Tuple

import networkx as nx
import numpy as np

from .config import CO_OCCUR_K, SIM_THRESHOLD, USG_JSON
from .utils import save_json


def build_usg(skills: List[str], neighbors: Dict[str, List[Tuple[str, float]]]) -> nx.Graph:
    g = nx.Graph()
    skills_set = set(skills)  # For fast lookup
    for skill in skills:
        g.add_node(skill)

    for skill, neighs in neighbors.items():
        if skill not in skills_set:
            continue
        for other, score in neighs:
            # Only add edges to skills that are in the current skills list
            if other in skills_set and score >= SIM_THRESHOLD:
                g.add_edge(skill, other, weight=float(score), type="similar_to")

    # lightweight co-occurrence edges
    for combo in itertools.combinations(skills, CO_OCCUR_K):
        for a, b in itertools.combinations(combo, 2):
            if g.has_edge(a, b):
                g[a][b]["weight"] += 0.1
                g[a][b]["type"] = g[a][b].get("type", "similar_to") + "+co_occurs_with"
            else:
                g.add_edge(a, b, weight=0.1, type="co_occurs_with")
    return g


def export_graph(g: nx.Graph) -> Dict:
    return nx.node_link_data(g)


def persist_usg(g: nx.Graph) -> None:
    payload = export_graph(g)
    save_json(USG_JSON, payload)


def compute_metrics(g: nx.Graph) -> Dict[str, float]:
    if g.number_of_nodes() == 0:
        return {}
    degree = dict(g.degree(weight="weight"))
    
    # Handle centrality computation - may fail for sparse/small graphs
    # The scipy.linalg.eig function has limitations with sparse matrices
    try:
        # Try eigenvector centrality first (uses numpy/scipy)
        centrality = nx.eigenvector_centrality_numpy(g, weight="weight", max_iter=100)
    except Exception as e:
        # Catch all exceptions including scipy sparse matrix errors
        # For small graphs, sparse matrices, or disconnected components, use fallback
        try:
            # Try iterative eigenvector centrality (more robust for sparse graphs)
            if g.number_of_edges() > 0:
                centrality = nx.eigenvector_centrality(g, weight="weight", max_iter=100, tol=1e-6)
            else:
                # No edges, use degree centrality
                centrality = nx.degree_centrality(g)
        except Exception:
            # Final fallback to degree centrality (always works)
            centrality = nx.degree_centrality(g)
    
    clustering = nx.clustering(g, weight="weight")
    
    if not degree.values():
        return {}
    
    metrics = {
        "avg_degree": float(np.mean(list(degree.values()))),
        "max_degree": float(np.max(list(degree.values()))),
        "avg_clustering": float(np.mean(list(clustering.values()))) if clustering else 0.0,
        "max_centrality": float(np.max(list(centrality.values()))) if centrality else 0.0,
    }
    return metrics


def community_spread(g: nx.Graph) -> Dict[str, int]:
    if g.number_of_nodes() == 0:
        return {}
    comms = nx.algorithms.community.greedy_modularity_communities(g, weight="weight")
    membership: Dict[str, int] = {}
    for idx, comm in enumerate(comms):
        for node in comm:
            membership[node] = idx
    return membership


def breadth_entropy(membership: Dict[str, int]) -> float:
    if not membership:
        return 0.0
    counts = defaultdict(int)
    for c in membership.values():
        counts[c] += 1
    total = sum(counts.values())
    if total == 0:
        return 0.0
    probs = [v / total for v in counts.values()]
    return float(-sum(p * np.log(p + 1e-9) for p in probs))

