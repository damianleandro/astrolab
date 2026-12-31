"""Capa de persistencia SQLite para AstroLab Open.

Gestiona dos tablas pensadas para el uso personal transparente:
1. `perfiles`: cartas natales guardadas por el usuario (propia, familia, ejemplos).
2. `predicciones`: diario de tránsitos y auditoría personal con opción de grupo de
   control aleatorio, respetando y ampliando el esquema original de `init_db.py`.
"""

from __future__ import annotations

import json
import os
import random
try:
    import sqlite3
except Exception:  # pragma: no cover - minimal cloud runtime without system libsqlite3
    sqlite3 = None  # type: ignore[assignment]
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "auditoria_historica.db"

RANDOM_CONTROL_STATEMENTS: list[str] = [
    "En estos días surgirá una conversación inesperada que aclarará un asunto pendiente.",
    "Notarás una necesidad mayor de ordenar tus tiempos o descansar del ruido habitual.",
    "Un detalle práctico pequeño requerirá revisión antes de dar por cerrada una tarea.",
    "Sentirás impulso de retomar un proyecto personal o idea que habías postergado.",
    "Una persona cercana reflejará una preocupación parecida a la tuya, abriendo diálogo útil.",
    "Te convendrá equilibrar entusiasmo con paciencia frente a una decisión cotidiana.",
]

SCHEMA = """
CREATE TABLE IF NOT EXISTS perfiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    fecha TEXT NOT NULL,
    hora TEXT,
    hora_desconocida INTEGER NOT NULL DEFAULT 0,
    ciudad TEXT NOT NULL,
    lat REAL NOT NULL,
    lon REAL NOT NULL,
    timezone TEXT NOT NULL,
    sistema_casas TEXT NOT NULL DEFAULT 'whole_sign',
    notas TEXT DEFAULT '',
    creado_en TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS predicciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha_emision TEXT NOT NULL,
    escuela TEXT NOT NULL,
    evento_astronomico TEXT,
    categoria TEXT NOT NULL,
    enunciado_es TEXT NOT NULL,
    ventana_inicio TEXT NOT NULL,
    ventana_fin TEXT NOT NULL,
    resultado_verificado INTEGER,
    puntaje_usuario INTEGER,
    notas_verificacion TEXT
);
"""


FALLBACK_DB_PATH = Path("/tmp/auditoria_historica.db")
FALLBACK_JSON_PATH = Path("/tmp/astrolab_store.json")


def _load_json_store() -> dict:
    if FALLBACK_JSON_PATH.exists():
        try:
            return json.loads(FALLBACK_JSON_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    return {"perfiles": [], "predicciones": [], "next_profile_id": 1, "next_pred_id": 1}


def _save_json_store(store: dict) -> None:
    FALLBACK_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    FALLBACK_JSON_PATH.write_text(json.dumps(store, ensure_ascii=False, indent=2), encoding="utf-8")


def get_db_path() -> Path:
    raw = os.environ.get("DB_PATH")
    if raw:
        p = Path(raw)
        return p if p.is_absolute() else (PROJECT_ROOT / p)
    try:
        DEFAULT_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        if os.access(DEFAULT_DB_PATH.parent, os.W_OK):
            return DEFAULT_DB_PATH
    except OSError:
        pass
    return FALLBACK_DB_PATH


def _connect():
    db_path = get_db_path()
    try:
        if db_path.parent:
            db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(db_path)
    except (OSError, sqlite3.OperationalError):
        FALLBACK_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(FALLBACK_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
    except sqlite3.OperationalError:
        pass
    return conn


def init_db() -> Path:
    """Initialize database tables safely (idempotent)."""
    if sqlite3 is None:
        if not FALLBACK_JSON_PATH.exists():
            _save_json_store(_load_json_store())
        return FALLBACK_JSON_PATH
    db_path = get_db_path()
    with _connect() as conn:
        conn.executescript(SCHEMA)
    return db_path


# --- Perfiles personales ---

def list_profiles() -> list[dict]:
    init_db()
    if sqlite3 is None:
        return list(reversed(_load_json_store()["perfiles"]))
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM perfiles ORDER BY id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def create_profile(payload: dict) -> dict:
    init_db()
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if sqlite3 is None:
        store = _load_json_store()
        item = {
            "id": store["next_profile_id"],
            "nombre": payload["nombre"].strip(),
            "fecha": payload["fecha"].strip(),
            "hora": None if payload.get("hora_desconocida") else payload.get("hora"),
            "hora_desconocida": 1 if payload.get("hora_desconocida") else 0,
            "ciudad": payload["ciudad"].strip(),
            "lat": float(payload["lat"]),
            "lon": float(payload["lon"]),
            "timezone": payload["timezone"].strip(),
            "sistema_casas": payload.get("sistema_casas", "whole_sign"),
            "notas": (payload.get("notas") or "").strip(),
            "creado_en": now_iso,
        }
        store["next_profile_id"] += 1
        store["perfiles"].append(item)
        _save_json_store(store)
        return item
    with _connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO perfiles (
                nombre, fecha, hora, hora_desconocida, ciudad, lat, lon,
                timezone, sistema_casas, notas, creado_en
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["nombre"].strip(),
                payload["fecha"].strip(),
                None if payload.get("hora_desconocida") else payload.get("hora"),
                1 if payload.get("hora_desconocida") else 0,
                payload["ciudad"].strip(),
                float(payload["lat"]),
                float(payload["lon"]),
                payload["timezone"].strip(),
                payload.get("sistema_casas", "whole_sign"),
                (payload.get("notas") or "").strip(),
                now_iso,
            ),
        )
        row = conn.execute("SELECT * FROM perfiles WHERE id = ?", (cur.lastrowid,)).fetchone()
    return dict(row)


def delete_profile(profile_id: int) -> bool:
    init_db()
    if sqlite3 is None:
        store = _load_json_store()
        before = len(store["perfiles"])
        store["perfiles"] = [p for p in store["perfiles"] if p["id"] != profile_id]
        if len(store["perfiles"]) < before:
            _save_json_store(store)
            return True
        return False
    with _connect() as conn:
        cur = conn.execute("DELETE FROM perfiles WHERE id = ?", (profile_id,))
    return cur.rowcount > 0


# --- Diario y Auditoría Personal ---

def list_predictions(limit: int = 50) -> list[dict]:
    init_db()
    cap = max(1, min(limit, 200))
    if sqlite3 is None:
        return list(reversed(_load_json_store()["predicciones"]))[:cap]
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM predicciones ORDER BY id DESC LIMIT ?",
            (cap,),
        ).fetchall()
    return [dict(row) for row in rows]


def create_prediction(payload: dict, create_control_pair: bool = False) -> dict:
    init_db()
    today = datetime.now(timezone.utc).date()
    fecha_emision = today.isoformat()
    ventana_inicio = payload.get("ventana_inicio") or today.isoformat()
    ventana_fin = payload.get("ventana_fin") or (today + timedelta(days=7)).isoformat()

    if sqlite3 is None:
        store = _load_json_store()
        main_row = {
            "id": store["next_pred_id"],
            "fecha_emision": fecha_emision,
            "escuela": payload.get("escuela", "occidental"),
            "evento_astronomico": (payload.get("evento_astronomico") or "").strip() or None,
            "categoria": payload.get("categoria", "personal"),
            "enunciado_es": payload["enunciado_es"].strip(),
            "ventana_inicio": ventana_inicio,
            "ventana_fin": ventana_fin,
            "resultado_verificado": None,
            "puntaje_usuario": None,
            "notas_verificacion": None,
        }
        store["next_pred_id"] += 1
        store["predicciones"].append(main_row)
        control_row = None
        if create_control_pair:
            control_row = {
                "id": store["next_pred_id"],
                "fecha_emision": fecha_emision,
                "escuela": "control_azar",
                "evento_astronomico": "Grupo de control aleatorio (sin base astrológica)",
                "categoria": payload.get("categoria", "personal"),
                "enunciado_es": random.choice(RANDOM_CONTROL_STATEMENTS),
                "ventana_inicio": ventana_inicio,
                "ventana_fin": ventana_fin,
                "resultado_verificado": None,
                "puntaje_usuario": None,
                "notas_verificacion": None,
            }
            store["next_pred_id"] += 1
            store["predicciones"].append(control_row)
        _save_json_store(store)
        return {"registro": main_row, "control_pareado": control_row}

    with _connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO predicciones (
                fecha_emision, escuela, evento_astronomico, categoria,
                enunciado_es, ventana_inicio, ventana_fin,
                resultado_verificado, puntaje_usuario, notas_verificacion
            ) VALUES (?, ?, ?, ?, ?, ?, ?, NULL, NULL, NULL)
            """,
            (
                fecha_emision,
                payload.get("escuela", "occidental"),
                (payload.get("evento_astronomico") or "").strip() or None,
                payload.get("categoria", "personal"),
                payload["enunciado_es"].strip(),
                ventana_inicio,
                ventana_fin,
            ),
        )
        main_row = dict(conn.execute("SELECT * FROM predicciones WHERE id = ?", (cur.lastrowid,)).fetchone())

        control_row = None
        if create_control_pair:
            control_stmt = random.choice(RANDOM_CONTROL_STATEMENTS)
            cur_c = conn.execute(
                """
                INSERT INTO predicciones (
                    fecha_emision, escuela, evento_astronomico, categoria,
                    enunciado_es, ventana_inicio, ventana_fin,
                    resultado_verificado, puntaje_usuario, notas_verificacion
                ) VALUES (?, 'control_azar', 'Grupo de control aleatorio (sin base astrológica)', ?, ?, ?, ?, NULL, NULL, NULL)
                """,
                (
                    fecha_emision,
                    payload.get("categoria", "personal"),
                    control_stmt,
                    ventana_inicio,
                    ventana_fin,
                ),
            )
            control_row = dict(conn.execute("SELECT * FROM predicciones WHERE id = ?", (cur_c.lastrowid,)).fetchone())

    return {"registro": main_row, "control_pareado": control_row}


def verify_prediction(
    prediction_id: int,
    resultado_verificado: int,
    puntaje_usuario: int | None = None,
    notas_verificacion: str | None = None,
) -> dict | None:
    init_db()
    if resultado_verificado not in (0, 1):
        raise ValueError("resultado_verificado debe ser 0 (no ocurrió) o 1 (sí ocurrió).")
    if puntaje_usuario is not None and not (1 <= puntaje_usuario <= 5):
        raise ValueError("puntaje_usuario debe estar entre 1 y 5.")

    if sqlite3 is None:
        store = _load_json_store()
        for item in store["predicciones"]:
            if item["id"] == prediction_id:
                item["resultado_verificado"] = resultado_verificado
                item["puntaje_usuario"] = puntaje_usuario
                item["notas_verificacion"] = (notas_verificacion or "").strip() or None
                _save_json_store(store)
                return item
        return None

    with _connect() as conn:
        cur = conn.execute(
            """
            UPDATE predicciones
               SET resultado_verificado = ?,
                   puntaje_usuario = ?,
                   notas_verificacion = ?
             WHERE id = ?
            """,
            (
                resultado_verificado,
                puntaje_usuario,
                (notas_verificacion or "").strip() or None,
                prediction_id,
            ),
        )
        if cur.rowcount == 0:
            return None
        row = conn.execute("SELECT * FROM predicciones WHERE id = ?", (prediction_id,)).fetchone()
    return dict(row)


def delete_prediction(prediction_id: int) -> bool:
    init_db()
    if sqlite3 is None:
        store = _load_json_store()
        before = len(store["predicciones"])
        store["predicciones"] = [p for p in store["predicciones"] if p["id"] != prediction_id]
        if len(store["predicciones"]) < before:
            _save_json_store(store)
            return True
        return False
    with _connect() as conn:
        cur = conn.execute("DELETE FROM predicciones WHERE id = ?", (prediction_id,))
    return cur.rowcount > 0


def get_audit_stats() -> dict:
    """Compute honest personal verification statistics comparing astrological notes vs random control."""
    init_db()
    stats = {
        "astrolab": {"total": 0, "verificadas": 0, "aciertos": 0, "tasa_acierto_pct": None, "puntaje_promedio": None},
        "control_azar": {"total": 0, "verificadas": 0, "aciertos": 0, "tasa_acierto_pct": None, "puntaje_promedio": None},
    }
    if sqlite3 is None:
        buckets: dict[str, list[dict]] = {"astrolab": [], "control_azar": []}
        for item in _load_json_store()["predicciones"]:
            g = "control_azar" if item.get("escuela") == "control_azar" else "astrolab"
            buckets[g].append(item)
        for g, items in buckets.items():
            ver = sum(1 for x in items if x.get("resultado_verificado") is not None)
            aci = sum(1 for x in items if x.get("resultado_verificado") == 1)
            scores = [x["puntaje_usuario"] for x in items if x.get("puntaje_usuario") is not None]
            stats[g] = {
                "total": len(items),
                "verificadas": ver,
                "aciertos": aci,
                "tasa_acierto_pct": round(aci / ver * 100, 1) if ver > 0 else None,
                "puntaje_promedio": round(sum(scores) / len(scores), 2) if scores else None,
            }
        return stats

    with _connect() as conn:
        rows = conn.execute(
            """
            SELECT
                CASE WHEN escuela = 'control_azar' THEN 'control_azar' ELSE 'astrolab' END AS grupo,
                COUNT(*) AS total,
                SUM(CASE WHEN resultado_verificado IS NOT NULL THEN 1 ELSE 0 END) AS verificadas,
                SUM(CASE WHEN resultado_verificado = 1 THEN 1 ELSE 0 END) AS aciertos,
                AVG(puntaje_usuario) AS puntaje_promedio
            FROM predicciones
            GROUP BY grupo
            """
        ).fetchall()

    for row in rows:
        g = row["grupo"]
        ver = row["verificadas"] or 0
        aci = row["aciertos"] or 0
        stats[g] = {
            "total": row["total"],
            "verificadas": ver,
            "aciertos": aci,
            "tasa_acierto_pct": round(aci / ver * 100, 1) if ver > 0 else None,
            "puntaje_promedio": round(row["puntaje_promedio"], 2) if row["puntaje_promedio"] is not None else None,
        }
    return stats
