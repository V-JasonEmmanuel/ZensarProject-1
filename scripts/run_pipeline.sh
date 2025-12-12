#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python - <<'PY'
from pathlib import Path
from backend.src import config, ingest, extract, embeddings, graph, classify

sample_dir = config.RESUME_DIR
files = sorted(sample_dir.glob("*.txt"))
all_profiles = []
embedder = embeddings.EmbeddingService()

for f in files:
    resume_id, text = ingest.parse_resume(f)
    skills, evidence = extract.extract_skills(text)
    embedder.load_or_build(skills)
    neighbors = embedder.nearest(skills)
    g = graph.build_usg(skills, neighbors)
    metrics = graph.compute_metrics(g)
    membership = graph.community_spread(g)
    breadth = graph.breadth_entropy(membership)
    label = classify.shape_label(metrics, breadth)
    all_profiles.append((resume_id, skills, metrics, breadth, label))

print("Processed resumes:")
for rid, skills, metrics, breadth, label in all_profiles:
    print(f"- {rid}: {label} | {len(skills)} skills | breadth={breadth:.3f} depth={metrics.get('max_centrality',0):.3f}")
PY

