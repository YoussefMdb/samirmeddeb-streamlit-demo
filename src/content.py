from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

DOMAINS = [
    "Nature et environnement",
    "Développement et activités humaines",
    "Territoire et aménagement",
    "Culture, sciences et éducation",
    "Société et modes de vie",
    "Politique et gouvernance",
    "Autres thématiques",
]


def load_json(name: str) -> List[Dict[str, Any]]:
    path = DATA_DIR / name
    return json.loads(path.read_text(encoding="utf-8"))


def filter_items(
    items: List[Dict[str, Any]],
    q: str = "",
    domain: str = "Tous",
    author: str = "Tous",
    kind: str = "Tous",
) -> List[Dict[str, Any]]:
    qn = (q or "").strip().lower()

    def ok(it: Dict[str, Any]) -> bool:
        if domain != "Tous" and it.get("domain") != domain:
            return False
        if author != "Tous" and it.get("author") != author:
            return False
        if kind != "Tous" and it.get("kind") != kind:
            return False

        if qn:
            hay = " ".join(
                [
                    str(it.get("title", "")),
                    str(it.get("summary", "")),
                    str(it.get("author", "")),
                    " ".join(it.get("keywords", []) or []),
                ]
            ).lower()
            return qn in hay
        return True

    out = [it for it in items if ok(it)]
    return out
