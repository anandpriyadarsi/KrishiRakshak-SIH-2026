"""Small SQLite persistence layer for anonymous, device-scoped scan history."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path
from typing import Any

CLIENT_ID_PATTERN = re.compile(r"^[A-Za-z0-9-]{8,80}$")


class InvalidClientId(ValueError):
    """Raised when a client identifier is missing or malformed."""


def validate_client_id(value: str | None) -> str:
    client_id = (value or "").strip()
    if not CLIENT_ID_PATTERN.fullmatch(client_id):
        raise InvalidClientId(
            "A valid X-Client-ID header is required to keep history private to this device."
        )
    return client_id


def _client_hash(client_id: str) -> str:
    return hashlib.sha256(client_id.encode("utf-8")).hexdigest()


def _connect(database_path: str) -> sqlite3.Connection:
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialise_database(database_path: str) -> None:
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with _connect(str(path)) as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS analyses (
                id TEXT PRIMARY KEY,
                client_hash TEXT NOT NULL,
                filename TEXT NOT NULL,
                crop TEXT NOT NULL,
                location_label TEXT NOT NULL DEFAULT '',
                result_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_analyses_client_created
            ON analyses(client_hash, created_at DESC);
            """
        )


def save_analysis(
    database_path: str,
    client_id: str,
    filename: str,
    crop: str,
    location_label: str,
    result: dict[str, Any],
) -> None:
    # Persist only the fields needed by the history list. In particular, do
    # not retain the uploaded image, coordinates, weather payload, or soil
    # measurements in the local database.
    compact_result = {
        "id": result["id"],
        "generated_at": result["generated_at"],
        "diagnosis": {
            "disease": result.get("diagnosis", {}).get("disease", "Unknown"),
            "confidence": result.get("diagnosis", {}).get("confidence"),
            "source": result.get("diagnosis", {}).get("source", "unknown"),
        },
        "early_warning": {
            "level": result.get("early_warning", {}).get("level", "unknown"),
        },
    }
    with _connect(database_path) as connection:
        connection.execute(
            """
            INSERT INTO analyses(
                id, client_hash, filename, crop, location_label, result_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                result["id"],
                _client_hash(client_id),
                filename,
                crop,
                location_label,
                json.dumps(compact_result, ensure_ascii=False, separators=(",", ":")),
                result["generated_at"],
            ),
        )


def list_history(
    database_path: str, client_id: str, limit: int = 20
) -> list[dict[str, Any]]:
    with _connect(database_path) as connection:
        rows = connection.execute(
            """
            SELECT filename, crop, location_label, result_json, created_at
            FROM analyses
            WHERE client_hash = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (_client_hash(client_id), max(1, min(limit, 100))),
        ).fetchall()

    history: list[dict[str, Any]] = []
    for row in rows:
        result = json.loads(row["result_json"])
        diagnosis = result.get("diagnosis", {})
        warning = result.get("early_warning", {})
        history.append(
            {
                "id": result.get("id"),
                "filename": row["filename"],
                "crop": row["crop"],
                "location": row["location_label"],
                "disease": diagnosis.get("disease", "Unknown"),
                "confidence": diagnosis.get("confidence"),
                "source": diagnosis.get("source", "unknown"),
                "risk_level": warning.get("level", "unknown"),
                "created_at": row["created_at"],
            }
        )
    return history
