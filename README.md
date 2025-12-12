# From Flat Skill Lists to Semantic Graphs: A Dynamic Approach for Measuring T-Shaped Talent

End-to-end prototype that ingests resumes, builds a Universal Skill Graph (USG) with GenAI-assisted normalization, computes NetworkX metrics, classifies candidates as I/T/Pi-shaped, compares against a keyword baseline, and serves a React demo frontend.

## Repo layout
- `backend/` — FastAPI service and pipeline modules (`ingest`, `extract`, `embeddings`, `graph`, `classify`, `evaluate`, `api`).
- `frontend/` — React + Vite + Tailwind + shadcn UI demo with upload, profile, comparison, admin, and export.
- `data/` — seed canonical skills and synthetic sample resumes.
- `results/` — figures (matplotlib) and CSV outputs.
- `notebooks/` — reproducible exploration for data, USG construction, metrics, and evaluation.
- `paper/` — manuscript draft (KBS-ready Markdown + LaTeX stub).
- `scripts/` — helper scripts (pipeline runner, frontend start).

## Quickstart
1) **Backend**
   ```bash
   python -m venv .venv && . .venv/Scripts/activate  # or source .venv/bin/activate on Unix
   pip install -r requirements.txt
   uvicorn backend.src.api:app --reload --host 0.0.0.0 --port 8000
   ```
2) **Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3) **Pipeline (offline)**
   ```bash
   bash scripts/run_pipeline.sh
   ```

## Notes
- Prototype persistence uses JSON files under `data/`; swap in Neo4j by extending `graph.py`.
- All plots use matplotlib only.
- Sample resumes are synthetic/PII-masked; see `paper/ethics.md` for handling notes.

