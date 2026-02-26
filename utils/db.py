"""
SQLite-backed progress database.
Supports multiple student profiles, each with independent lesson progress.
"""

import sqlite3
import os

_DB_PATH = os.path.join(os.path.dirname(__file__), "..", ".coding_class.db")


def _conn():
    db = sqlite3.connect(_DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA journal_mode=WAL")
    return db


def init():
    with _conn() as db:
        # New multi-user schema (no-op if tables already exist)
        db.execute("""
            CREATE TABLE IF NOT EXISTS profile (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT NOT NULL,
                created_at TEXT DEFAULT (datetime('now', 'localtime'))
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS lesson_progress (
                profile_id    INTEGER NOT NULL,
                lesson_number INTEGER NOT NULL,
                title         TEXT,
                completed_at  TEXT,
                attempts      INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (profile_id, lesson_number)
            )
        """)
        _migrate_if_needed(db)


def _migrate_if_needed(db):
    """Upgrade from the old single-user schema (no profile_id column) if present."""
    cols = {row['name'] for row in db.execute("PRAGMA table_info(lesson_progress)")}
    if 'profile_id' in cols:
        return  # Already on new schema

    # Save whatever existed in the old tables
    try:
        old_profile = db.execute("SELECT * FROM profile").fetchone()
        old_progress = db.execute("SELECT * FROM lesson_progress").fetchall()
    except Exception:
        old_profile, old_progress = None, []

    # Rebuild tables with new schema
    db.execute("DROP TABLE IF EXISTS lesson_progress")
    db.execute("DROP TABLE IF EXISTS profile")
    db.execute("""
        CREATE TABLE profile (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now', 'localtime'))
        )
    """)
    db.execute("""
        CREATE TABLE lesson_progress (
            profile_id    INTEGER NOT NULL,
            lesson_number INTEGER NOT NULL,
            title         TEXT,
            completed_at  TEXT,
            attempts      INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY (profile_id, lesson_number)
        )
    """)

    # Re-insert old data under the same profile id so existing sessions still work
    if old_profile:
        db.execute(
            "INSERT INTO profile (id, name, created_at) VALUES (?, ?, ?)",
            (old_profile['id'], old_profile['name'], old_profile['created_at']),
        )
        for row in old_progress:
            db.execute(
                "INSERT INTO lesson_progress "
                "(profile_id, lesson_number, title, completed_at, attempts) "
                "VALUES (?, ?, ?, ?, ?)",
                (old_profile['id'], row['lesson_number'],
                 row['title'], row['completed_at'], row['attempts']),
            )


# ── Profiles ─────────────────────────────────────────────────────────────

def get_all_profiles() -> list[dict]:
    with _conn() as db:
        rows = db.execute("""
            SELECT p.id, p.name,
                   COUNT(CASE WHEN lp.completed_at IS NOT NULL THEN 1 END) AS completed
            FROM profile p
            LEFT JOIN lesson_progress lp ON lp.profile_id = p.id
            GROUP BY p.id
            ORDER BY p.created_at
        """).fetchall()
        return [dict(r) for r in rows]


def get_profile(profile_id: int) -> dict | None:
    with _conn() as db:
        row = db.execute(
            "SELECT id, name FROM profile WHERE id = ?", (profile_id,)
        ).fetchone()
        return dict(row) if row else None


def create_profile(name: str) -> int:
    with _conn() as db:
        cur = db.execute("INSERT INTO profile (name) VALUES (?)", (name,))
        return cur.lastrowid


def update_name(profile_id: int, name: str):
    with _conn() as db:
        db.execute("UPDATE profile SET name = ? WHERE id = ?", (name, profile_id))


def delete_profile(profile_id: int):
    with _conn() as db:
        db.execute("DELETE FROM lesson_progress WHERE profile_id = ?", (profile_id,))
        db.execute("DELETE FROM profile WHERE id = ?", (profile_id,))


# ── Lesson progress ───────────────────────────────────────────────────────

def get_completed(profile_id: int) -> list[int]:
    with _conn() as db:
        rows = db.execute(
            "SELECT lesson_number FROM lesson_progress "
            "WHERE profile_id = ? AND completed_at IS NOT NULL",
            (profile_id,),
        ).fetchall()
        return [r["lesson_number"] for r in rows]


def mark_completed(profile_id: int, lesson_number: int, title: str = ""):
    with _conn() as db:
        db.execute("""
            INSERT INTO lesson_progress (profile_id, lesson_number, title, completed_at)
                VALUES (?, ?, ?, datetime('now', 'localtime'))
            ON CONFLICT(profile_id, lesson_number) DO UPDATE SET
                completed_at = datetime('now', 'localtime'),
                title        = excluded.title
        """, (profile_id, lesson_number, title))


def reset_progress(profile_id: int):
    with _conn() as db:
        db.execute(
            "DELETE FROM lesson_progress WHERE profile_id = ?", (profile_id,)
        )
