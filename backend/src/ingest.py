import uuid
from pathlib import Path
from typing import Tuple

from PyPDF2 import PdfReader

from .config import UPLOAD_DIR


def save_upload(file_bytes: bytes, filename: str) -> Path:
    resume_id = uuid.uuid4().hex
    target = UPLOAD_DIR / f"{resume_id}_{filename}"
    target.write_bytes(file_bytes)
    return target


def parse_resume(path: Path) -> Tuple[str, str]:
    """
    Return resume_id (derived from filename) and extracted plain text.
    """
    resume_id = path.stem.split("_")[0]
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        text = path.read_text(encoding="utf-8", errors="ignore")
    cleaned = " ".join(text.split())
    return resume_id, cleaned

