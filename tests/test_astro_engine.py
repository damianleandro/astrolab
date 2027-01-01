"""Pruebas unitarias de los motores astronómico, multi-escuela, tarot y fuentes."""

from __future__ import annotations

import pytest

from src.core.astro_engine import (
    calculate_living_almanac,
    calculate_moon_phase,
    calculate_natal_chart,
    calculate_sky_today,
    calculate_synastry,
    compute_aspects,
    format_dms,
    longitude_to_sign_info,
)
from src.core.knowledge_base import get_atlas_catalog, get_glossary
from src.core.schools_engine import calculate_chinese_bazi, calculate_vedic_jyotish
from src.core.sources import SOURCES, list_sources
from src.core.tarot_data import draw_tarot


def test_natal_chart_known_date_madrid():
    chart = calculate_natal_chart(
        date_str="1990-06-15",
        time_str="12:00",
        lat=40.4168,
        lon=-3.7038,
        tz_name="Europe/Madrid",
        city_name="Madrid, España",
        house_system="whole_sign",
    )
    # 15 junio 1990: Sol está en Géminis (~24°)
    sun = next(p for p in chart["planets"] if p["name"] == "Sol")
    assert sun["sign"] == "Géminis"
    assert 23.0 <= sun["degree_in_sign"] <= 25.5
    assert chart["angles"] is not None
    assert len(chart["houses"]) == 12
    # Mediodía local en Madrid -> Sol sobre el horizonte -> Carta Diurna
    assert chart["sect"]["type"] == "Diurna"
    # Balance suma 10 planetas principales
    assert sum(v["count"] for v in chart["balance"]["elements"].values()) == 10
    assert sum(v["count"] for v in chart["balance"]["modalities"].values()) == 10


def test_longitude_rollover_never_emits_30_00():
    # 29.999° Aries debe avanzar limpiamente a 00°00' Tauro
    info_tau = longitude_to_sign_info(29.999)
    assert info_tau["sign"] == "Tauro"
    assert info_tau["formatted"] == "00°00' Tauro"
    assert info_tau["degree_in_sign"] == 0.0

    # 359.999° Piscis debe envolver a 00°00' Aries
    info_ari = longitude_to_sign_info(359.999)
    assert info_ari["sign"] == "Aries"
    assert info_ari["formatted"] == "00°00' Aries"

    # format_dms directo tampoco produce 30°00'
    assert format_dms(29.999) == "00°00'"


def test_true_node_orb_is_capped_at_3_5_deg():
    bodies = [
        {"name": "Sol", "glyph": "☉", "longitude": 10.0},
        {"name": "Nodo Norte", "glyph": "☊", "longitude": 14.5},  # 4.5° > 3.5°
    ]
    assert compute_aspects(bodies) == []

    bodies_tight = [
        {"name": "Sol", "glyph": "☉", "longitude": 10.0},
        {"name": "Nodo Norte", "glyph": "☊", "longitude": 13.0},  # 3.0° <= 3.5°
    ]
    aspects = compute_aspects(bodies_tight)
    assert len(aspects) == 1
    assert aspects[0]["aspect"] == "Conjunción"
    assert aspects[0]["orb"] <= 3.5


def test_moon_phase_new_moon_text_and_swiss_moshier_accuracy():
    phase = calculate_moon_phase(100.0, 105.0)
    assert phase["name"] == "Luna Nueva"
    assert "±22,5°" in phase["description"]
    assert "se acercan a su conjunción" in phase["description"]

    swiss = SOURCES["SWISS"]
    assert "FLG_MOSEPH" in swiss["title"] or "FLG_MOSEPH" in swiss["summary"]
    assert "Moshier" in swiss["summary"]


def test_natal_chart_unknown_time_omits_ascendant_and_houses():
    chart = calculate_natal_chart(
        date_str="1990-06-15",
        time_str=None,
        lat=40.4168,
        lon=-3.7038,
        tz_name="Europe/Madrid",
        time_unknown=True,
    )
    assert chart["angles"] is None
    assert chart["houses"] == []
    assert chart["sect"] is None
    assert "no calculado" in chart["big_three"]["ascendant"]["title"].lower()


def test_placidus_polar_fallback_to_whole_sign():
    chart = calculate_natal_chart(
        date_str="1995-03-21",
        time_str="09:00",
        lat=70.0,
        lon=20.0,
        tz_name="Europe/Oslo",
        house_system="placidus",
    )
    assert chart["meta"]["house_system"] == "whole_sign"
    assert chart["meta"]["house_note"] is not None


def test_invalid_date_raises_value_error():
    with pytest.raises(ValueError):
        calculate_natal_chart(date_str="1990-02-30", time_str="12:00")


def test_vedic_sidereal_offset_and_nakshatra():
    vedic = calculate_vedic_jyotish("1990-06-15", "12:00", 40.4168, -3.7038, "Europe/Madrid")
    # Lahiri ayanamsa en 1990 ronda ~23.72°
    assert 23.0 <= vedic["ayanamsa_deg"] <= 24.5
    # Sol tropical ~84° Géminis -> sidéreo ~60.3° (Géminis 0°) o Tauro 29°-Géminis 0°
    assert vedic["sun_rashi"]["sign"] in ("Tauro", "Géminis")
    assert 1 <= vedic["nakshatra"]["number"] <= 27
    assert 1 <= vedic["nakshatra"]["pada"] <= 4


def test_chinese_bazi_exact_day_pillar_and_lichun():
    # 2024-01-01 es Jia-Zi (甲子) en el ciclo sexagenario de días, y aún año solar 2023 (antes de Li Chun ~Feb 4)
    bazi = calculate_chinese_bazi("2024-01-01", "12:00", "Asia/Shanghai")
    assert bazi["solar_year_used"] == 2023
    day_pillar = bazi["pillars"][2]
    assert day_pillar["chinese"] == "甲子"
    assert bazi["day_master"]["pinyin"] == "Jia"

    # 2024-02-10 ya pasó Li Chun -> año solar 2024 (Dragón de Madera Yang, 甲辰)
    bazi_2024 = calculate_chinese_bazi("2024-02-10", "12:00", "Asia/Shanghai")
    assert bazi_2024["solar_year_used"] == 2024
    assert bazi_2024["pillars"][0]["chinese"] == "甲辰"


def test_living_almanac_lunations_ingresses_and_pillars():
    almanac = calculate_living_almanac("Europe/Madrid", days_ahead=30)
    assert almanac["solar_season"]["season_title"]
    assert almanac["solar_season"]["classical_vs_modern"]
    # En 30 días siempre ocurre al menos 1 Luna Nueva y 1 Luna Llena (ciclo sinódico 29.53 días)
    lunation_types = {l["type"] for l in almanac["lunations"]}
    assert "Luna Nueva" in lunation_types
    assert "Luna Llena" in lunation_types
    assert all("local_datetime" in l and "utc_datetime" in l and l["note"] for l in almanac["lunations"])
    assert len(almanac["ingresses"]) >= 1
    assert all("es_reingreso_retrogrado" in ing for ing in almanac["ingresses"])
    assert len(almanac["living_pillars"]) == 4
    assert all(asp["orb"] <= 3.5 for asp in almanac["sky_aspects"])


def test_atlas_and_glossary_reference_all_22_sources():
    all_source_ids = set(SOURCES.keys())
    assert len(all_source_ids) == 22

    glossary = get_glossary()
    assert len(glossary) == 22
    glossary_sources = {sid for entry in glossary for sid in entry["sources"]}
    assert glossary_sources == all_source_ids
    assert all(entry.get("deep_explanation") and entry.get("concrete_example") for entry in glossary)

    video_slugs = {entry["slug"] for entry in glossary if entry.get("video")}
    assert {"ecliptica", "tropical-sidereo", "historia-zodiaco", "retrogrado", "nodos-lunares"}.issubset(video_slugs)
    retro_entry = next(e for e in glossary if e["slug"] == "retrogrado")
    assert retro_entry["video"]["youtube_id"]
    assert len(retro_entry.get("extra_videos", [])) >= 1

    atlas = get_atlas_catalog()
    assert len(atlas["signs"]) == 12
    assert len(atlas["planets"]) == 11
    assert len(atlas["houses"]) == 12
    assert len(atlas["aspects"]) == 5
    assert len(atlas["beginner_guide"]) == 3
    assert len(atlas["life_cycles"]) == 3

    atlas_sources = set()
    for s in atlas["signs"]:
        atlas_sources.update(s["sources"])
        assert s["classical_vs_modern"]
        assert s["extended_meaning"]
    for p in atlas["planets"]:
        atlas_sources.update(p["sources"])
        assert p["extended_meaning"]
        assert p["retrograde_natal_vs_transit"]
    for h in atlas["houses"]:
        atlas_sources.update(h["sources"])
        assert h["extended_meaning"]
    for a in atlas["aspects"]:
        atlas_sources.update(a["sources"])
        assert a["extended_meaning"]
        assert a["example"]
    for step in atlas["beginner_guide"]:
        atlas_sources.update(step["sources"])
    for cyc in atlas["life_cycles"]:
        atlas_sources.update(cyc["sources"])
    assert atlas_sources == all_source_ids


def test_synastry_unknown_time_moon_approximation_and_no_percentage():
    chart_a = calculate_natal_chart("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    chart_b = calculate_natal_chart(
        "1990-06-15", None, -34.6037, -58.3816, "America/Argentina/Buenos_Aires", "Buenos Aires, Argentina", time_unknown=True
    )
    syn = calculate_synastry(chart_a, chart_b, label_a="Ana", label_b="Luis")
    assert set(syn["groups"].keys()) == {"fluidez_apoyo", "fusion_intensidad", "dialogo_reto"}
    assert "compatibility_pct" not in syn
    assert "porcentaje" not in str(syn["element_synthesis"]["summary"]).lower()

    all_items = [
        item
        for grp in syn["groups"].values()
        for item in grp["items"]
    ]
    moon_b_aspects = [item for item in all_items if item["planet_b"] == "Luna"]
    assert len(moon_b_aspects) >= 1
    assert all(item["moon_approximate"] is True for item in moon_b_aspects)
    assert all("±6°" in (item["moon_note"] or "") for item in moon_b_aspects)


def test_life_cycles_saturn_jupiter_and_nodes_returns():
    from src.core.astro_engine import calculate_life_cycles

    chart = calculate_natal_chart("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    cycles = calculate_life_cycles(chart)

    saturn_returns = cycles["cycles"]["saturno"]["returns"]
    assert len(saturn_returns) == 2
    assert 28.0 <= saturn_returns[0]["age_years"] <= 30.5
    assert 57.5 <= saturn_returns[1]["age_years"] <= 60.5
    assert saturn_returns[0]["primary_date"].startswith("2020-")

    jupiter = cycles["cycles"]["jupiter"]
    assert len(jupiter["returns"]) >= 5
    assert jupiter["highlighted_return"] is not None
    assert 11.0 <= jupiter["returns"][0]["age_years"] <= 12.8

    nodes = cycles["cycles"]["nodos_lunares"]
    assert len(nodes["returns"]) >= 3
    assert 17.8 <= nodes["returns"][0]["age_years"] <= 19.5

    source_ids = {s["id"] for s in cycles["sources"]}
    assert {"SWISS", "IAU-NASA", "GRE-1976", "HAN-1976", "BRA-1992"}.issubset(source_ids)


def test_sky_today_and_tarot_artwork_and_sources():
    from pathlib import Path
    from src.core.tarot_data import TAROT_IMG_DIR, list_all_major_arcana

    sky = calculate_sky_today("Europe/Madrid")
    assert len(sky["planets"]) == 11
    assert 0.0 <= sky["moon_phase"]["illumination_pct"] <= 100.0

    tarot = draw_tarot(3, allow_reversed=False)
    assert len(tarot["cards"]) == 3
    assert all(not c["is_reversed"] for c in tarot["cards"])
    assert all(c["image_url"].startswith("/static/img/tarot/") and c["artwork_source"] for c in tarot["cards"])

    gallery = list_all_major_arcana()
    assert len(gallery) == 22
    for card in gallery:
        num = card["number"]
        filename = Path(card["image_url"]).name
        assert (TAROT_IMG_DIR / filename).exists(), f"Missing artwork file for arcana {num}: {filename}"
        if num <= 10:
            assert card["image_url"].endswith(".webp")
            assert card["artwork_source"] == "Nano Banana 3 (Gemini)"
        else:
            assert card["image_url"].endswith(".svg")
            assert card["artwork_source"] == "Grabado vectorial AstroLab"
        assert card["extended_meaning"]
        assert card["light_and_shadow"]["light"] and card["light_and_shadow"]["shadow"]

    assert len(list_sources()) == 22


def test_personal_tarot_profile_and_reduction():
    from src.core.tarot_data import build_personal_tarot_profile

    chart = calculate_natal_chart(
        date_str="1990-06-15",
        time_str="10:30",
        lat=40.4168,
        lon=-3.7038,
        tz_name="Europe/Madrid",
        city_name="Madrid, España",
    )
    profile = build_personal_tarot_profile(
        date_str="1990-06-15",
        natal_chart=chart,
        name="Clara",
        reference_year=2027,
    )
    assert profile["person_name"] == "Clara"
    assert profile["current_year"] == 2027
    # 15 + 06 + 1990 = 2011 -> 2+0+1+1 = 4 (El Emperador)
    assert profile["birth_arcana"]["card"]["number"] == 4
    assert "2011" in profile["birth_arcana"]["formula"]
    # 15 + 06 + 2027 = 2048 -> 2+0+4+8 = 14 (La Templanza)
    assert profile["year_arcana"]["card"]["number"] == 14
    assert len(profile["big_three_arcana"]) == 3
    assert profile["transparency_note"]
    assert len(profile["sources"]) >= 3

    # Unknown birth time omits Ascendant from Big Three arcana
    chart_no_time = calculate_natal_chart(
        date_str="1990-06-15",
        time_str=None,
        lat=40.4168,
        lon=-3.7038,
        tz_name="Europe/Madrid",
        time_unknown=True,
    )
    profile_no_time = build_personal_tarot_profile("1990-06-15", natal_chart=chart_no_time)
    assert len(profile_no_time["big_three_arcana"]) == 2

    # Reduction to 22 maps cleanly to 0 (El Loco): 12 + 12 + 1960 = 1984 -> 1+9+8+4 = 22 -> 0
    profile_fool = build_personal_tarot_profile("1960-12-12")
    assert profile_fool["birth_arcana"]["card"]["number"] == 0
    assert "22 → 0" in profile_fool["birth_arcana"]["formula"]


def test_draw_personal_tarot_with_and_without_profile():
    from src.core.astro_engine import calculate_personal_transits
    from src.core.tarot_data import draw_personal_tarot

    chart = calculate_natal_chart("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    transits = calculate_personal_transits(chart, tz_name="Europe/Madrid")

    res = draw_personal_tarot(
        count=3,
        allow_reversed=True,
        natal_chart=chart,
        transits_data=transits,
        person_name="Clara",
        birth_date="1990-06-15",
        intention="Claridad en mi proyecto creativo",
    )
    assert res["personalized"] is True
    assert "Clara" in res["greeting"]
    assert res["intention"] == "Claridad en mi proyecto creativo"
    assert "100% aleatorio" in res["methodology_note"]
    assert res["personal_profile"] is not None
    assert len(res["cards"]) == 3
    for card in res["cards"]:
        assert card["element"] in ("Fuego", "Tierra", "Aire", "Agua")
        assert isinstance(card["personal_badges"], list)
        assert isinstance(card["personal_connections"], list)
        assert len(card["personal_connections"]) >= 1

    # Without natal chart or birth date -> general reflective draw
    general = draw_personal_tarot(count=1, allow_reversed=False)
    assert general["personalized"] is False
    assert general["personal_profile"] is None
    assert len(general["cards"]) == 1
    assert general["cards"][0]["is_reversed"] is False


def test_personal_transits_enriched_fields_and_sources():
    from src.core.astro_engine import calculate_personal_transits

    chart = calculate_natal_chart("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    data = calculate_personal_transits(chart, tz_name="Europe/Madrid")
    assert "transits" in data
    src_ids = {s["id"] for s in data["sources"]}
    assert {"SWISS", "HAN-1976", "BRA-1992", "GRE-1976"}.issubset(src_ids)

    valid_phases = {
        "Aplicativo (acercándose al punto exacto)",
        "Separativo (alejándose del punto exacto)",
    }
    for t in data["transits"]:
        assert t["phase"] in valid_phases
        assert isinstance(t["duration_hint"], str) and t["duration_hint"]
        assert t["natal_house"] is not None and 1 <= t["natal_house"] <= 12
        assert isinstance(t["natal_house_area"], str) and t["natal_house_area"]
        assert isinstance(t["plain_explanation"], str) and len(t["plain_explanation"]) > 40
        assert isinstance(t["practical_tips"], list) and len(t["practical_tips"]) == 2
        assert isinstance(t["reflection_question"], str) and "?" in t["reflection_question"]
        t_src_ids = {s["id"] for s in t["sources"]}
        assert {"HAN-1976", "BRA-1992", "GRE-1976"}.issubset(t_src_ids)


def test_upcoming_transits_14_days_and_compare_house_systems():
    from src.core.astro_engine import calculate_upcoming_transits, compare_house_systems

    chart = calculate_natal_chart("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    cal = calculate_upcoming_transits(chart, tz_name="Europe/Madrid", days=14)
    assert cal["days"] == 14
    assert cal["timezone"] == "Europe/Madrid"
    assert cal["count"] == len(cal["events"])
    assert len(cal["events"]) >= 1
    # Verify chronological ordering and fields
    jds = [ev["julian_day"] for ev in cal["events"]]
    assert jds == sorted(jds)
    for ev in cal["events"]:
        assert ev["planet_a"] != "Luna"
        assert ev["aspect"] in ("Conjunción", "Sextil", "Cuadratura", "Trígono", "Oposición")
        assert ev["local_datetime"] and ev["utc_datetime"]
        assert ev["brief_explanation"]

    cmp = compare_house_systems("1990-06-15", "10:30", 40.4168, -3.7038, "Europe/Madrid", "Madrid, España")
    assert cmp["total_planets"] == 11
    assert cmp["changed_count"] + cmp["unchanged_count"] == cmp["total_planets"]
    assert len(cmp["planets_comparison"]) == 11
    for row in cmp["planets_comparison"]:
        assert 1 <= row["whole_sign_house"] <= 12
        assert 1 <= row["placidus_house"] <= 12
        assert row["changed"] == (row["whole_sign_house"] != row["placidus_house"])
    cmp_sources = {s["id"] for s in cmp["sources"]}
    assert {"VAL-175", "BREN-2017", "SAS-1985"}.issubset(cmp_sources)


