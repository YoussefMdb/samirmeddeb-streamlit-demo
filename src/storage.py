from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "app.db"
VISITS_PATH = DATA_DIR / "visits.json"


def _ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def init_db() -> None:
    _ensure_data_dir()
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS forum_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            title TEXT NOT NULL,
            author_name TEXT,
            author_email TEXT,
            domain TEXT,
            category TEXT,
            content TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            name TEXT,
            email TEXT,
            subject TEXT,
            message TEXT NOT NULL
        )
        """
    )

    con.commit()
    con.close()


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def add_forum_post(
    title: str,
    content: str,
    domain: str = "",
    category: str = "Contribution",
    author_name: str = "",
    author_email: str = "",
) -> None:
    init_db()
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute(
        """
        INSERT INTO forum_posts (created_at, title, author_name, author_email, domain, category, content)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (_utc_now_iso(), title.strip(), author_name.strip(), author_email.strip(), domain.strip(), category.strip(), content.strip()),
    )
    con.commit()
    con.close()


def list_forum_posts(limit: int = 50) -> List[Dict[str, Any]]:
    init_db()
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute(
        "SELECT * FROM forum_posts ORDER BY id DESC LIMIT ?",
        (int(limit),),
    )
    rows = [dict(r) for r in cur.fetchall()]
    con.close()
    return rows


def add_contact_message(
    message: str,
    name: str = "",
    email: str = "",
    subject: str = "",
) -> None:
    init_db()
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute(
        """
        INSERT INTO contact_messages (created_at, name, email, subject, message)
        VALUES (?, ?, ?, ?, ?)
        """,
        (_utc_now_iso(), name.strip(), email.strip(), subject.strip(), message.strip()),
    )
    con.commit()
    con.close()


def bump_visits_once_per_session(session_key: str) -> int:
    """
    Incrémente un compteur global 1 fois par session Streamlit.
    Sur Streamlit Cloud, le fichier peut être reset à certains redéploiements -> ok pour démo.
    """
    _ensure_data_dir()

    # Load
    if VISITS_PATH.exists():
        try:
            data = json.loads(VISITS_PATH.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    else:
        data = {}

    total = int(data.get("total", 0))
    seen = set(data.get("seen_sessions", []))

    if session_key not in seen:
        total += 1
        seen.add(session_key)

    data["total"] = total
    # On limite la taille du fichier
    data["seen_sessions"] = list(sorted(seen))[-5000:]

    VISITS_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return total
