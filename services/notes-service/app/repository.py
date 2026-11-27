"""Storage layer. The only module that imports sqlite3."""
import sqlite3
import threading
from datetime import datetime, timezone

from .domain import Note


class NotesRepository:
    def __init__(self, path: str = ":memory:"):
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._lock = threading.Lock()
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, owner TEXT NOT NULL, "
            "text TEXT NOT NULL, created_at TEXT NOT NULL)"
        )

    def add(self, owner: str, text: str) -> Note:
        created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        with self._lock:
            cur = self._db.execute(
                "INSERT INTO notes (owner, text, created_at) VALUES (?, ?, ?)",
                (owner, text, created_at),
            )
            self._db.commit()
        return Note(id=cur.lastrowid, owner=owner, text=text, created_at=created_at)

    def list(self, owner: str | None = None) -> list[Note]:
        query = "SELECT id, owner, text, created_at FROM notes"
        params: tuple = ()
        if owner is not None:
            query += " WHERE owner = ?"
            params = (owner,)
        with self._lock:
            rows = self._db.execute(query + " ORDER BY id", params).fetchall()
        return [Note(*row) for row in rows]
