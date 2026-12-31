"""Pruebas de integración para los endpoints FastAPI y persistencia SQLite."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src.app.main import app


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    db_file = tmp_path / "test_auditoria.db"
    monkeypatch.setenv("DB_PATH", str(db_file))
    with TestClient(app) as tc:
        yield tc


def test_homepage_and_health(client: TestClient):
    res = client.get("/")
    assert res.status_code == 200
    assert "AstroLab Open" in res.text

    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"


def test_api_carta_full_and_legacy_compat(client: TestClient):
    res = client.post(
        "/api/carta",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Madrid",
            "sistema_casas": "whole_sign",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert "carta_natal" in body
    assert "escuelas" in body
    assert "transitos_hoy" in body
    assert body["carta_natal"]["big_three"]["sun"]["title"] == "Sol en Géminis"

    # Compatibilidad hacia atrás v0.1
    legacy = client.post("/api/carta", json={"anio": 1990, "mes": 6, "dia": 15, "hora_utc": 12.0})
    assert legacy.status_code == 200
    assert legacy.json()["carta_natal"]["meta"]["date"] == "1990-06-15"


def test_api_profiles_and_journal_with_control(client: TestClient):
    # Crear perfil
    create_p = client.post(
        "/api/perfiles",
        json={
            "nombre": "Perfil Test",
            "fecha": "1988-11-04",
            "hora": "08:15",
            "ciudad": "Barcelona, España",
            "lat": 41.3874,
            "lon": 2.1686,
            "timezone": "Europe/Madrid",
        },
    )
    assert create_p.status_code == 201
    pid = create_p.json()["perfil"]["id"]

    listed = client.get("/api/perfiles").json()["perfiles"]
    assert any(p["id"] == pid for p in listed)

    # Crear registro en diario con control pareado
    create_j = client.post(
        "/api/diario",
        json={
            "escuela": "occidental",
            "evento_astronomico": "Mercurio trígono Sol",
            "categoria": "trabajo",
            "enunciado_es": "Conversación clara para cerrar un acuerdo esta semana.",
            "crear_control_pareado": True,
        },
    )
    assert create_j.status_code == 201
    jdata = create_j.json()
    assert jdata["registro"]["escuela"] == "occidental"
    assert jdata["control_pareado"]["escuela"] == "control_azar"

    # Verificar registro principal
    rec_id = jdata["registro"]["id"]
    ver = client.patch(
        f"/api/diario/{rec_id}",
        json={"resultado_verificado": 1, "puntaje_usuario": 5, "notas_verificacion": "Ocurrió el jueves."},
    )
    assert ver.status_code == 200
    assert ver.json()["estadisticas"]["astrolab"]["tasa_acierto_pct"] == 100.0

    # Eliminar perfil y registro
    assert client.delete(f"/api/perfiles/{pid}").status_code == 200
    assert client.delete(f"/api/diario/{rec_id}").status_code == 200


def test_api_cities_glossary_sources_and_tarot(client: TestClient):
    assert len(client.get("/api/ciudades?q=mad").json()["ciudades"]) >= 1
    assert len(client.get("/api/glosario?q=ascendente").json()["terminos"]) >= 1
    assert len(client.get("/api/fuentes").json()["fuentes"]) == 13
    assert client.get("/api/fuentes/PTO-150").status_code == 200
    assert client.get("/api/tarot/3").status_code == 200
    assert client.get("/api/tarot/99").status_code == 400


def test_api_unknown_city_returns_honest_400_unless_manual_coords(client: TestClient):
    res = client.post(
        "/api/carta",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Ciudad Inventada XYZ",
        },
    )
    assert res.status_code == 400
    assert "Ajustes manuales" in res.json()["detail"]

    # Con coordenadas manuales y timezone sí debe calcular correctamente
    ok = client.post(
        "/api/carta",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Pueblo Remoto",
            "lat": -13.1631,
            "lon": -72.5450,
            "timezone": "America/Lima",
        },
    )
    assert ok.status_code == 200
    assert ok.json()["carta_natal"]["meta"]["city"] == "Pueblo Remoto"


def test_api_almanaque_endpoint(client: TestClient):
    res = client.get("/api/almanaque?tz=Europe/Madrid")
    assert res.status_code == 200
    data = res.json()
    assert data["timezone"] == "Europe/Madrid"
    assert "solar_season" in data and data["solar_season"]["season_title"]
    assert len(data["lunations"]) >= 2
    assert len(data["ingresses"]) >= 1
    assert len(data["living_pillars"]) == 4


def test_api_atlas_endpoint_complete_and_13_sources(client: TestClient):
    res = client.get("/api/atlas")
    assert res.status_code == 200
    atlas = res.json()
    assert len(atlas["signs"]) == 12
    assert len(atlas["planets"]) == 11
    assert len(atlas["houses"]) == 12
    assert len(atlas["aspects"]) == 5
    assert len(atlas["beginner_guide"]) == 3

    all_ids = {f["id"] for f in client.get("/api/fuentes").json()["fuentes"]}
    referenced = set()
    for bucket in ("signs", "planets", "houses", "aspects", "beginner_guide"):
        for item in atlas[bucket]:
            referenced.update(item.get("sources", []))
    assert referenced == all_ids


def test_api_sinastria_endpoint(client: TestClient):
    res = client.post(
        "/api/sinastria",
        json={
            "persona_a": {
                "nombre": "Elena",
                "fecha": "1990-06-15",
                "hora": "10:30",
                "ciudad": "Madrid, España",
            },
            "persona_b": {
                "nombre": "Mateo",
                "fecha": "1992-11-08",
                "hora_desconocida": True,
                "ciudad": "Buenos Aires, Argentina",
            },
        },
    )
    assert res.status_code == 200
    syn = res.json()
    assert syn["person_a"]["label"] == "Elena"
    assert syn["person_b"]["label"] == "Mateo"
    assert syn["person_b"]["time_unknown"] is True
    assert "element_synthesis" in syn
    assert set(syn["groups"].keys()) == {"fluidez_apoyo", "fusion_intensidad", "dialogo_reto"}
    assert "compatibility_score" not in syn
    assert "epistemological_note" in syn
    source_ids = {s["id"] for s in syn["sources"]}
    assert {"RUD-1936", "GRE-1976", "EPIST-FORER"}.issubset(source_ids)

