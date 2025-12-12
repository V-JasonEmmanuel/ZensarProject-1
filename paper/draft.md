# From Flat Skill Lists to Semantic Graphs: A Dynamic Approach for Measuring T-Shaped Talent

## Abstract (draft)
Keyword systems miss semantic relatedness and breadth-depth patterns. We propose a GenAI-assisted Universal Skill Graph (USG) that normalizes resumes, embeds skills, constructs a weighted semantic graph, and applies NetworkX analytics to classify I/T/Pi-shaped talent. Experiments show improved shape classification over keyword baselines.

## Methods (capsule)
- **Extraction**: lightweight LLM-ready pipeline with canonical skill lookup; stores evidence snippets for explainability.
- **Embeddings**: sentence-transformers + FAISS kNN for similarity edges.
- **Graph**: heterogeneous edges (similar_to, co_occurs_with), NetworkX metrics, community spread, breadth entropy.
- **Shape detection**: depth via centrality; breadth via entropy; peaks for Pi.
- **Baseline**: keyword Jaccard/BM25; compare accuracy/precision/recall/F1.

## Reproducibility
- Code in `backend/` and notebooks under `notebooks/`.
- Data: synthetic resumes in `data/sample_resumes`; seed skills in `data/skills_seed.json`.
- Plots: matplotlib only; saved to `results/figures`.
- PII: synthetic or masked; see `paper/ethics.md`.

