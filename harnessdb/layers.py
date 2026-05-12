from __future__ import annotations

import hashlib
import re
from pathlib import Path

from harnessdb.indexing import project_file_uri
from harnessdb.project import Project


def context_layers_for_file(project: Project, path: Path, *, include_l2: bool = False) -> dict:
    text = _read_text(path)
    relative = path.relative_to(project.workspace_dir).as_posix()
    words = re.findall(r"[A-Za-z0-9_./-]+", text)
    first_lines = [line.strip() for line in text.splitlines() if line.strip()][:8]
    l0 = first_lines[0] if first_lines else relative
    l1 = "\n".join(first_lines[:6])[:1200] or relative
    result = {
        "uri": project_file_uri(project, path),
        "path": relative,
        "hash": hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()[:16],
        "l0": {
            "kind": "abstract",
            "text": l0[:240],
            "token_estimate": _estimate_tokens(l0),
        },
        "l1": {
            "kind": "overview",
            "text": l1,
            "token_estimate": _estimate_tokens(l1),
            "signals": sorted(set(words[:80]))[:24],
        },
        "l2": {
            "kind": "content",
            "loaded": include_l2,
            "uri": project_file_uri(project, path),
            "token_estimate": _estimate_tokens(text),
        },
    }
    if include_l2:
        result["l2"]["text"] = text[:8000]
    return result


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4) if text else 0
