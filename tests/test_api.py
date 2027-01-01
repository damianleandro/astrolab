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
    glossary_all = client.get("/api/glosario").json()["terminos"]
    assert len(glossary_all) == 22
    assert len(client.get("/api/glosario?q=ascendente").json()["terminos"]) >= 1
    retro = next(t for t in glossary_all if t["slug"] == "retrogrado")
    assert retro["video"]["youtube_id"]
    assert retro["concrete_example"]

    assert len(client.get("/api/fuentes").json()["fuentes"]) == 22
    assert client.get("/api/fuentes/PTO-150").status_code == 200
    assert client.get("/api/fuentes/IAU-NASA").status_code == 200

    # Tarot gallery & draw
    gal_res = client.get("/api/tarot/galeria")
    assert gal_res.status_code == 200
    gal = gal_res.json()
    assert gal["total"] == 22
    assert len(gal["cartas"]) == 22
    assert gal["cartas"][0]["image_url"] == "/static/img/tarot/00.webp"
    assert gal["cartas"][11]["image_url"] == "/static/img/tarot/11.svg"
    assert all(c["artwork_source"] and c["extended_meaning"] for c in gal["cartas"])

    assert client.get("/api/tarot/3").status_code == 200
    assert client.get("/api/tarot/99").status_code == 400


def test_api_geocodificar_local_and_global_fallback(client: TestClient, monkeypatch: pytest.MonkeyPatch):
    # Local fast-path city
    res_mad = client.get("/api/geocodificar?q=Madrid")
    assert res_mad.status_code == 200
    mad = res_mad.json()
    assert mad["encontrado"] is True
    assert mad["tz"] == "Europe/Madrid"
    assert mad["source"] == "catalogo_local"

    # Global fallback mocked cleanly for deterministic offline testing
    from src.app import main as app_main

    def fake_geocode(q: str):
        if "tandil" in q.lower():
            return {
                "name": "Tandil",
                "country": "Argentina",
                "display_name": "Tandil, Buenos Aires, Argentina",
                "lat": -37.3217,
                "lon": -59.1332,
                "tz": "America/Argentina/Buenos_Aires",
                "timezone": "America/Argentina/Buenos_Aires",
                "source": "open-meteo",
            }
        return None

    monkeypatch.setattr(app_main, "geocode_city", fake_geocode)
    res_tandil = client.get("/api/geocodificar?q=Tandil, Argentina")
    assert res_tandil.status_code == 200
    t_body = res_tandil.json()
    assert t_body["source"] == "open-meteo"
    assert t_body["lat"] == -37.3217
    assert t_body["timezone"] == "America/Argentina/Buenos_Aires"

    # Unknown city returns 404 on /api/geocodificar
    assert client.get("/api/geocodificar?q=CiudadInventadaXYZ999").status_code == 404


def test_api_unknown_city_returns_honest_400_unless_manual_coords(client: TestClient, monkeypatch: pytest.MonkeyPatch):
    from src.app import main as app_main

    monkeypatch.setattr(app_main, "geocode_city", lambda q: None)

    res = client.post(
        "/api/carta",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Ciudad Inventada XYZ",
        },
    )
    assert res.status_code == 400
    assert "Coordenadas y zona horaria" in res.json()["detail"]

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
    body = ok.json()
    assert body["carta_natal"]["meta"]["city"] == "Pueblo Remoto"
    # Bi-Wheel sky_planets included in transitos_hoy
    assert len(body["transitos_hoy"]["sky_planets"]) == 11


def test_api_ciclos_vitales_endpoint(client: TestClient):
    res = client.post(
        "/api/ciclos-vitales",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Madrid, España",
            "lat": 40.4168,
            "lon": -3.7038,
            "timezone": "Europe/Madrid",
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["birth_date"] == "1990-06-15"
    assert len(data["cycles"]["saturno"]["returns"]) == 2
    assert data["cycles"]["jupiter"]["highlighted_return"] is not None
    assert len(data["cycles"]["nodos_lunares"]["returns"]) >= 3
    assert data["cycles"]["saturno"]["guide"]["id"] == "retorno_saturno"


def test_api_almanaque_endpoint(client: TestClient):
    res = client.get("/api/almanaque?tz=Europe/Madrid")
    assert res.status_code == 200
    data = res.json()
    assert data["timezone"] == "Europe/Madrid"
    assert "solar_season" in data and data["solar_season"]["season_title"]
    assert len(data["lunations"]) >= 2
    assert len(data["ingresses"]) >= 1
    assert len(data["living_pillars"]) == 4


def test_api_atlas_endpoint_complete_and_22_sources(client: TestClient):
    res = client.get("/api/atlas")
    assert res.status_code == 200
    atlas = res.json()
    assert len(atlas["signs"]) == 12
    assert len(atlas["planets"]) == 11
    assert len(atlas["houses"]) == 12
    assert len(atlas["aspects"]) == 5
    assert len(atlas["beginner_guide"]) == 3
    assert len(atlas["life_cycles"]) == 3

    all_ids = {f["id"] for f in client.get("/api/fuentes").json()["fuentes"]}
    assert len(all_ids) == 22
    referenced = set()
    for bucket in ("signs", "planets", "houses", "aspects", "beginner_guide", "life_cycles"):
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


def test_api_carta_includes_tarot_personal_and_personal_tarot_endpoint(client: TestClient):
    # POST /api/carta returns tarot_personal tied to the user's name and natal chart
    carta_res = client.post(
        "/api/carta",
        json={
            "nombre": "Lucía",
            "fecha": "1990-06-15",
            "hora": "10:30",
            "ciudad": "Madrid, España",
            "sistema_casas": "whole_sign",
        },
    )
    assert carta_res.status_code == 200
    carta_body = carta_res.json()
    assert "tarot_personal" in carta_body
    tp = carta_body["tarot_personal"]
    assert tp["person_name"] == "Lucía"
    assert tp["birth_arcana"]["card"]["number"] == 4
    assert len(tp["big_three_arcana"]) == 3

    # POST /api/tarot/personal with complete birth data + intention
    personal_res = client.post(
        "/api/tarot/personal",
        json={
            "cantidad": 3,
            "invertidas": True,
            "intencion": "¿Qué priorizar esta semana?",
            "nombre": "Lucía",
            "fecha": "1990-06-15",
            "hora": "10:30",
            "hora_desconocida": False,
            "ciudad": "Madrid, España",
            "lat": 40.4168,
            "lon": -3.7038,
            "timezone": "Europe/Madrid",
            "sistema_casas": "whole_sign",
        },
    )
    assert personal_res.status_code == 200
    p_body = personal_res.json()
    assert p_body["personalized"] is True
    assert "Lucía" in p_body["greeting"]
    assert p_body["intention"] == "¿Qué priorizar esta semana?"
    assert p_body["personal_profile"]["birth_arcana"]["card"]["number"] == 4
    assert len(p_body["cards"]) == 3
    assert all(len(c["personal_connections"]) >= 1 for c in p_body["cards"])

    # POST /api/tarot/personal without birth data (general mode)
    general_res = client.post(
        "/api/tarot/personal",
        json={
            "cantidad": 1,
            "invertidas": False,
            "intencion": "Claridad general",
        },
    )
    assert general_res.status_code == 200
    g_body = general_res.json()
    assert g_body["personalized"] is False
    assert g_body["personal_profile"] is None
    assert g_body["intention"] == "Claridad general"
    assert len(g_body["cards"]) == 1
    assert g_body["cards"][0]["is_reversed"] is False


def test_api_transitos_redactar_and_calendario(client: TestClient):
    payload = {
        "nombre": "Sofía",
        "fecha": "1990-06-15",
        "hora": "10:30",
        "ciudad": "Madrid, España",
        "lat": 40.4168,
        "lon": -3.7038,
        "timezone": "Europe/Madrid",
        "sistema_casas": "whole_sign",
    }

    res_write = client.post("/api/transitos/redactar", json={**payload, "forzar_actualizacion": False})
    assert res_write.status_code == 200
    w = res_write.json()
    assert w["mode"] in ("gemini-helium", "editorial_local")
    assert w["mode_label"]
    assert w["headline"]
    assert w["panorama_general"]
    assert isinstance(w["transito_protagonista"], dict)
    assert all(w["transito_protagonista"].get(k) for k in ("titulo", "explicacion", "casa_y_ritmo"))
    assert isinstance(w["consejos_practicos"], list) and len(w["consejos_practicos"]) == 3
    assert w["pregunta_del_dia"]
    assert w["aviso_transparencia"]
    assert len(w["sources"]) >= 4

    res_cal = client.post("/api/transitos/calendario", json={**payload, "dias": 14})
    assert res_cal.status_code == 200
    c = res_cal.json()
    assert c["days"] == 14
    assert c["count"] == len(c["events"])
    assert len(c["events"]) >= 1
    assert c["events"][0]["local_datetime"]
    assert c["events"][0]["brief_explanation"]


def test_api_casas_comparar_with_time_and_unknown_time_400(client: TestClient):
    ok = client.post(
        "/api/casas/comparar",
        json={
            "fecha": "1990-06-15",
            "hora": "10:30",
            "hora_desconocida": False,
            "ciudad": "Madrid, España",
            "lat": 40.4168,
            "lon": -3.7038,
            "timezone": "Europe/Madrid",
        },
    )
    assert ok.status_code == 200
    body = ok.json()
    assert body["total_planets"] == 11
    assert body["changed_count"] + body["unchanged_count"] == 11
    assert len(body["planets_comparison"]) == 11
    assert body["pedagogical_note"]

    err = client.post(
        "/api/casas/comparar",
        json={
            "fecha": "1990-06-15",
            "hora": None,
            "hora_desconocida": True,
            "ciudad": "Madrid, España",
            "lat": 40.4168,
            "lon": -3.7038,
            "timezone": "Europe/Madrid",
        },
    )
    assert err.status_code == 400
    assert "hora" in err.json()["detail"].lower()



