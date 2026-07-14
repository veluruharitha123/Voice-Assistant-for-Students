import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "database" / "reminders.db"


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS reminders (id INTEGER PRIMARY KEY, message TEXT, remind_at TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT, created_at TEXT)"
    )
    return conn


def add_reminder(message: str, remind_at: str) -> None:
    """Add a reminder to the database."""
    conn = _connect()
    conn.execute(
        "INSERT INTO reminders (message, remind_at) VALUES (?, ?)",
        (message, remind_at),
    )
    conn.commit()
    conn.close()


def list_reminders() -> list[tuple[int, str, str]]:
    """Return all saved reminders."""
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, message, remind_at FROM reminders ORDER BY remind_at")
    entries = cursor.fetchall()
    conn.close()
    return entries


def delete_reminder(reminder_id: int) -> bool:
    """Delete a reminder by ID."""
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM reminders WHERE id = ?", (reminder_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted


def save_note(content: str) -> None:
    """Save a note to the database."""
    conn = _connect()
    conn.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (content, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()


def read_notes() -> list[tuple[int, str, str]]:
    """Return all saved notes."""
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, content, created_at FROM notes ORDER BY created_at DESC")
    entries = cursor.fetchall()
    conn.close()
    return entries


def format_reminder(entry: tuple[int, str, str]) -> str:
    """Format a reminder entry."""
    reminder_id, message, remind_at = entry
    return f"{reminder_id}: {message} at {remind_at}"


def format_note(entry: tuple[int, str, str]) -> str:
    """Format a note entry."""
    note_id, content, created_at = entry
    return f"{note_id}: {content} (saved {created_at})"


def get_due_reminders() -> list[tuple[int, str, str]]:
    """Return reminders that are due or past due."""
    now = datetime.now().isoformat()
    conn = _connect()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, message, remind_at FROM reminders WHERE remind_at <= ? ORDER BY remind_at",
        (now,),
    )
    entries = cursor.fetchall()
    conn.close()
    return entries
