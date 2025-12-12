import pathlib


ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.parent / "data"
RESULTS_DIR = ROOT.parent / "results"
RESUME_DIR = DATA_DIR / "sample_resumes"
USG_JSON = DATA_DIR / "universal_skill_graph.json"
SKILL_SEED = DATA_DIR / "skills_seed.json"
FEEDBACK_JSON = DATA_DIR / "feedback.json"

# Embedding and graph parameters
EMBED_MODEL = "sentence-transformers/all-mpnet-base-v2"
FAISS_INDEX_PATH = DATA_DIR / "skill_index.faiss"
TOP_K_SIMILAR = 5
SIM_THRESHOLD = 0.5
CO_OCCUR_K = 3

# Shape thresholds (tunable)
DEPTH_Z_T = 0.5
DEPTH_Z_PI = 0.8
BREADTH_ENTROPY_T = 0.7
BREADTH_ENTROPY_I = 0.3

# API settings
UPLOAD_DIR = DATA_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

