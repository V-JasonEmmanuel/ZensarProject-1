import json
from pathlib import Path
from typing import Any, Dict, Iterable, List


def load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def window(iterable: Iterable[str], n: int) -> List[str]:
    buf: List[str] = []
    for token in iterable:
        buf.append(token)
        if len(buf) > n:
            buf.pop(0)
        if len(buf) == n:
            yield " ".join(buf)

