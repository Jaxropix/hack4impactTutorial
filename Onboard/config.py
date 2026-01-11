from __future__ import annotations
from pathlib import Path

DB_PATH: Path = Path(__file__).resolve().parents[1] / "roadmap.db"
DB_PATH = DB_PATH.resolve()
if not DB_PATH.exists():  
    raise FileNotFoundError(f"Database file not found at: {DB_PATH}")
