from __future__ import annotations
import sqlite3
from pathlib import Path
from typing import Optional, Any
db_path = Path("study.db")

#接続
def get_conn(db_path: Path = db_path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

#初期化
def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS daily_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,     --'YYYY-MM-DD'
        subject TEXT NOT NULL,
        time_min INTEGER NOT NULL CHECK(time_min >= 0),
        achievement REAL NOT NULL CHECK(achievement >= 0 AND achievement <= 100),
        understanding REAL NOT NULL CHECK(understanding >= 0 AND understanding <= 100),
        created_at TEXT NOT NULL DEFAULT (datetime('now')),
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        UNIQUE(date, subject)
        );
        """
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_daily_logs_date ON daily_logs(date);")
    conn.commit()

#追加・更新
def upsert_log(
        conn: sqlite3.Connection,
        date: str,
        subject: str,
        time_min: int,
        achievement: float,
        understanding: float,
) -> None:
    conn.execute(
        """
        INSERT INTO daily_logs (date, subject, time_min, achievement, understanding, updated_at)
        VALUES(?, ?, ?, ?, ?, datetime('now'))
        ON CONFLICT(date, subject) DO UPDATE SET
        time_min = excluded.time_min,
        achievement = excluded.achievement,
        understanding = excluded.understanding,
        updated_at = datetime('now');
        """,
        (date, subject, time_min, achievement, understanding),
    )
    conn.commit()


#削除
def delete_log(conn: sqlite3.Connection, date: str, subject: str) -> int:
    cur = conn.execute(
        "DELETE FROM daily_logs WHERE date = ? AND subject = ?;",
        (date, subject),
    )
    conn.commit()
    return cur.rowcount


#一覧取得（検索）
def list_log(
        conn: sqlite3.Connection,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        subject: Optional[str] = None,
) -> list[dict]:
    clauses = []
    params: list[Any] = []

    if date_from is not None:
        clauses.append("date >= ?")
        params.append(date_from)

    if date_to is not None:
        clauses.append("date <= ?")
        params.append(date_to)

    if subject is not None:
        clauses.append("subject = ?")
        params.append(subject)

    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    cur = conn.execute(
        f"""
        SELECT id, date, subject, time_min, achievement, understanding, created_at
        FROM daily_logs
        {where}
        ORDER BY date ASC, subject ASC;
        """,
        params,
    )
    return [dict(r) for r in cur.fetchall()]

#学習深度
def calc_depth(row: dict) -> float:
    #depth = achievement(%) * understanding(%) / 100
    return (row["achievement"]/100.0 * row["understanding"]/100.0) * 100.0

#教科一覧
def list_subject(conn: sqlite3.Connection) -> list[str]:
    cur = conn.execute("SELECT DISTINCT subject FROM daily_logs ORDER BY subject ASC;")
    return [r["subject"] for r in cur.fetchall()]