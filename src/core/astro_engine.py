"""Motor astronómico principal de AstroLab Open basado en Swiss Ephemeris (pyswisseph).

Calcula cartas natales completas (planetas, signos, grados, retrogradaciones, casas
Signos Enteros y Placidus, aspectos ptolemaicos, dignidades esenciales, balance de
elementos/modalidades y secta), el cielo actual con fase lunar, y tránsitos personales.
"""

from __future__ import annotations

import math
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import swisseph as swe

from src.core.editorial_content import (
    INGRESS_GUIDES,
    LIFE_CYCLE_GUIDES,
    LIVING_ALMANAC_PILLARS,
    LUNATION_GUIDES,
    SIGN_SEASON_ESSAYS,
    build_ingress_note,
    build_lunation_note,
    build_synastry_summary,
)
from src.core.knowledge_base import (
    ASPECTS_META,
    ELEMENTS_META,
    HOUSES_META,
    MODALITIES_META,
    PLANETS_META,
    SIGNS,
    get_essential_dignity,
    get_sign_by_index,
)
from src.core.sources import resolve_sources

SWE_FLAGS = swe.FLG_MOSEPH | swe.FLG_SPEED
_ALMANAC_CACHE: dict[tuple[str, str, int], tuple[float, dict]] = {}
_ALMANAC_CACHE_TTL_SECONDS = 20 * 60

PLANET_IDS: list[tuple[str, int]] = [
    ("Sol", swe.SUN),
    ("Luna", swe.MOON),
    ("Mercurio", swe.MERCURY),
    ("Venus", swe.VENUS),
    ("Marte", swe.MARS),
    ("Júpiter", swe.JUPITER),
    ("Saturno", swe.SATURN),
    ("Urano", swe.URANUS),
    ("Neptuno", swe.NEPTUNE),
    ("Plutón", swe.PLUTO),
    ("Nodo Norte", swe.TRUE_NODE),
]


def format_dms(degree_in_sign: float) -> str:
    """Format decimal degrees within a sign as DD°MM' without ever rolling over to 30°00'."""
    total_min = int(round((degree_in_sign % 30.0) * 60)) % (30 * 60)
    deg = total_min // 60
    minutes = total_min % 60
    return f"{deg:02d}°{minutes:02d}'"


def longitude_to_sign_info(longitude: float) -> dict:
    """Convert ecliptic longitude (0..360) into sign metadata and degree inside sign.

    Normalizes to integer arcminutes modulo 360° first so boundary values like
    29.999° roll cleanly into 00°00' of the next sign instead of displaying 30°00'.
    """
    lon = longitude % 360.0
    total_min = int(round(lon * 60)) % (360 * 60)
    sign_idx = total_min // (30 * 60)
    rem_min = total_min % (30 * 60)
    deg = rem_min // 60
    minutes = rem_min % 60
    deg_in_sign = round(rem_min / 60.0, 2)
    dms = f"{deg:02d}°{minutes:02d}'"
    sign = get_sign_by_index(sign_idx)
    return {
        "longitude": round(lon, 4),
        "sign_index": sign_idx,
        "sign": sign["name"],
        "sign_id": sign["id"],
        "glyph": sign["glyph"],
        "element": sign["element"],
        "modality": sign["modality"],
        "degree_in_sign": deg_in_sign,
        "formatted": f"{dms} {sign['name']}",
        "short_formatted": f"{dms} {sign['glyph']}",
    }


def parse_local_to_utc(
    date_str: str,
    time_str: str | None,
    tz_name: str,
    time_unknown: bool = False,
) -> tuple[datetime, float, str]:
    """Parse local YYYY-MM-DD and HH:MM in an IANA timezone to UTC datetime and Julian Day."""
    try:
        year, month, day = [int(p) for p in date_str.strip().split("-")]
    except Exception as exc:
        raise ValueError("La fecha debe tener formato AAAA-MM-DD (ejemplo: 1990-06-15).") from exc

    if not (1800 <= year <= 2150):
        raise ValueError("Por precisión de efemérides y husos horarios, ingresa un año entre 1800 y 2150.")

    if time_unknown or not time_str:
        hour, minute = 12, 0
    else:
        try:
            parts = time_str.strip().split(":")
            hour, minute = int(parts[0]), int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError
        except Exception as exc:
            raise ValueError("La hora debe tener formato HH:MM en 24 horas (ejemplo: 14:30).") from exc

    try:
        tz = ZoneInfo(tz_name)
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Zona horaria no reconocida: '{tz_name}'. Usa formato IANA como 'Europe/Madrid'.") from exc

    try:
        local_dt = datetime(year, month, day, hour, minute, 0, tzinfo=tz)
    except ValueError as exc:
        raise ValueError(f"Fecha de calendario no válida: {date_str}.") from exc

    utc_dt = local_dt.astimezone(timezone.utc)
    utc_hour_decimal = utc_dt.hour + utc_dt.minute / 60.0 + utc_dt.second / 3600.0
    jd = swe.julday(utc_dt.year, utc_dt.month, utc_dt.day, utc_hour_decimal)
    utc_offset = local_dt.strftime("%z")
    utc_offset_fmt = f"UTC{utc_offset[:3]}:{utc_offset[3:]}" if len(utc_offset) == 5 else "UTC"
    return utc_dt, jd, utc_offset_fmt


def _in_arc(lon: float, start: float, end: float) -> bool:
    """Return True if ecliptic longitude lon lies in circular arc [start, end)."""
    span = (end - start) % 360.0
    dist = (lon - start) % 360.0
    return dist < span


def _assign_house(lon: float, cusps: list[float], asc_sign_idx: int, house_system: str) -> int:
    if house_system == "whole_sign":
        sign_idx = int((lon % 360.0) // 30)
        return ((sign_idx - asc_sign_idx) % 12) + 1
    for idx in range(12):
        start = cusps[idx]
        end = cusps[(idx + 1) % 12]
        if _in_arc(lon, start, end):
            return idx + 1
    return 1


def compute_aspects(
    bodies_a: list[dict],
    bodies_b: list[dict] | None = None,
    orb_scale: float = 1.0,
) -> list[dict]:
    """Compute Ptolemaic major aspects either within one list or between two lists (transits)."""
    aspects: list[dict] = []
    cross = bodies_b is not None
    list_b = bodies_b if cross else bodies_a

    for i, p1 in enumerate(bodies_a):
        start_j = 0 if cross else i + 1
        for j in range(start_j, len(list_b)):
            p2 = list_b[j]
            if not cross and p1["name"] == p2["name"]:
                continue
            # Avoid noisy node-to-outer aspects unless tight
            diff = abs((p1["longitude"] - p2["longitude"] + 180.0) % 360.0 - 180.0)
            for aspect_name, meta in ASPECTS_META.items():
                max_orb = meta["orb"] * orb_scale
                if p1["name"] in ("Sol", "Luna") or p2["name"] in ("Sol", "Luna"):
                    max_orb = min(max_orb + 1.0 * orb_scale, 9.0 * orb_scale)
                # Cap orb strictly when True Node (Nodo Norte) is involved to avoid noisy aspects
                if p1["name"] == "Nodo Norte" or p2["name"] == "Nodo Norte":
                    max_orb = min(max_orb, 3.5 * orb_scale, 3.5)
                orb = abs(diff - meta["angle"])
                if orb <= max_orb:
                    exactness = max(0, min(100, int(round((1 - orb / max_orb) * 100))))
                    aspects.append(
                        {
                            "planet_a": p1["name"],
                            "glyph_a": p1["glyph"],
                            "planet_b": p2["name"],
                            "glyph_b": p2["glyph"],
                            "aspect": aspect_name,
                            "glyph": meta["glyph"],
                            "angle": meta["angle"],
                            "exact_angle": round(diff, 2),
                            "orb": round(orb, 2),
                            "exactness_pct": exactness,
                            "nature": meta["nature"],
                            "tone": meta["tone"],
                            "plain_meaning": meta["plain_meaning"],
                            "extended_meaning": meta.get("extended_meaning", ""),
                            "example": meta.get("example", ""),
                            "advice": meta["advice"],
                            "summary": _build_aspect_sentence(p1["name"], p2["name"], aspect_name, cross),
                            "sources": resolve_sources(meta["sources"]),
                        }
                    )
                    break

    aspects.sort(key=lambda item: item["orb"])
    return aspects


def _build_aspect_sentence(p1: str, p2: str, aspect: str, is_transit: bool) -> str:
    verb_map = {
        "Conjunción": "fusiona e intensifica su energía junto a",
        "Sextil": "abre una ventana de cooperación y oportunidad con",
        "Cuadratura": "crea una tensión creativa que pide ajuste activo con",
        "Trígono": "fluye en armonía y respaldo natural con",
        "Oposición": "invita a buscar equilibrio consciente frente a",
    }
    verb = verb_map.get(aspect, "se relaciona con")
    if is_transit:
        return f"{p1} en tránsito {verb} tu {p2} natal."
    return f"Tu {p1} {verb} tu {p2} natal."


def calculate_moon_phase(sun_lon: float, moon_lon: float) -> dict:
    """Calculate astronomical Moon phase name, angle, and illumination percentage."""
    elongation = (moon_lon - sun_lon) % 360.0
    illumination = round((1.0 - math.cos(math.radians(elongation))) / 2.0 * 100.0, 1)

    phases = [
        (22.5, "Luna Nueva", "🌑", "Inicio de ciclo lunar: el Sol y la Luna se acercan a su conjunción (±22,5°). Momento clásico para sembrar intenciones claras."),
        (67.5, "Creciente Iluminante", "🌒", "La luz lunar comienza a crecer: buen momento para dar los primeros pasos concretos."),
        (112.5, "Cuarto Creciente", "🌓", "Tensión constructiva (90°): momento de resolver obstáculos iniciales y comprometerse con una acción."),
        (157.5, "Gibosa Creciente", "🌔", "Fase de refinamiento y ajuste fino antes de la culminación del ciclo."),
        (202.5, "Luna Llena", "🌕", "Oposición Sol–Luna (180°): máxima iluminación y claridad sobre lo que maduró en las últimas dos semanas."),
        (247.5, "Gibosa Menguante", "🌖", "Fase de compartir aprendizajes, evaluar resultados y agradecer lo recogido."),
        (292.5, "Cuarto Menguante", "🌗", "Tiempo de soltar lo que ya cumplió su función y reordenar prioridades."),
        (337.5, "Menguante Balsámica", "🌘", "Cierre silencioso del mes lunar: ideal para descansar, depurar y preparar el próximo ciclo."),
    ]
    chosen = phases[0]
    for limit, name, emoji, desc in phases:
        if elongation < limit:
            chosen = (limit, name, emoji, desc)
            break

    return {
        "name": chosen[1],
        "emoji": chosen[2],
        "elongation_deg": round(elongation, 1),
        "illumination_pct": illumination,
        "description": chosen[3],
        "sources": resolve_sources(["SWISS", "RUD-1936"]),
    }


def calculate_natal_chart(
    date_str: str,
    time_str: str | None = "12:00",
    lat: float = 40.4168,
    lon: float = -3.7038,
    tz_name: str = "Europe/Madrid",
    city_name: str = "Madrid, España",
    house_system: str = "whole_sign",
    time_unknown: bool = False,
) -> dict:
    """Calculate a complete Western Tropical natal chart with plain-Spanish explanations and sources."""
    if not (-90.0 <= lat <= 90.0) or not (-180.0 <= lon <= 180.0):
        raise ValueError("Coordenadas geográficas fuera de rango (latitud -90..90, longitud -180..180).")

    utc_dt, jd, utc_offset = parse_local_to_utc(date_str, time_str, tz_name, time_unknown=time_unknown)

    effective_house_system = house_system if house_system in ("whole_sign", "placidus") else "whole_sign"
    house_note = None
    if effective_house_system == "placidus" and abs(lat) >= 66.0:
        effective_house_system = "whole_sign"
        house_note = (
            "En latitudes polares (> 66°) el sistema Placidus presenta indefiniciones matemáticas; "
            "se utilizó automáticamente el sistema clásico de Signos Enteros."
        )

    # Calculate angles and houses when birth time is known
    angles = None
    houses_list: list[dict] = []
    asc_lon = None
    asc_sign_idx = 0
    cusps: list[float] = []

    if not time_unknown:
        hsys_code = b"P" if effective_house_system == "placidus" else b"W"
        raw_cusps, ascmc = swe.houses(jd, lat, lon, hsys_code)
        cusps = [round(c % 360.0, 4) for c in raw_cusps[:12]]
        asc_lon = ascmc[0] % 360.0
        mc_lon = ascmc[1] % 360.0
        dsc_lon = (asc_lon + 180.0) % 360.0
        ic_lon = (mc_lon + 180.0) % 360.0
        asc_info = longitude_to_sign_info(asc_lon)
        mc_info = longitude_to_sign_info(mc_lon)
        asc_sign_idx = asc_info["sign_index"]
        asc_sign_data = get_sign_by_index(asc_sign_idx)

        angles = {
            "ascendant": {
                **asc_info,
                "label": "Ascendente (ASC)",
                "plain_meaning": asc_sign_data["asc_meaning"],
                "reflection": asc_sign_data["reflection"],
                "sources": resolve_sources(["SWISS", "VAL-175", "BREN-2017"]),
            },
            "midheaven": {
                **mc_info,
                "label": "Medio Cielo (MC)",
                "plain_meaning": (
                    f"Tu Medio Cielo en {mc_info['sign']} sugiere que tu camino vocacional y tu presencia "
                    f"pública se nutren de cualidades de {mc_info['sign']}: {', '.join(get_sign_by_index(mc_info['sign_index'])['keywords'][:3]).lower()}."
                ),
                "sources": resolve_sources(["SWISS", "VAL-175", "LIL-1647"]),
            },
            "descendant": longitude_to_sign_info(dsc_lon),
            "imum_coeli": longitude_to_sign_info(ic_lon),
        }

        for idx in range(12):
            cusp_lon = (asc_sign_idx * 30.0 + idx * 30.0) % 360.0 if effective_house_system == "whole_sign" else cusps[idx]
            cusp_info = longitude_to_sign_info(cusp_lon)
            h_meta = HOUSES_META[idx]
            houses_list.append(
                {
                    "number": idx + 1,
                    "cusp_longitude": round(cusp_lon, 4),
                    "sign": cusp_info["sign"],
                    "glyph": cusp_info["glyph"],
                    "formatted": cusp_info["formatted"],
                    "name": h_meta["name"],
                    "area": h_meta["area"],
                    "plain_meaning": h_meta["plain_meaning"],
                    "extended_meaning": h_meta.get("extended_meaning", ""),
                    "reflection": h_meta["reflection"],
                    "planets_in_house": [],
                    "sources": resolve_sources(h_meta["sources"]),
                }
            )

    # Calculate planets
    planets: list[dict] = []
    elements_count = {"Fuego": 0, "Tierra": 0, "Aire": 0, "Agua": 0}
    modalities_count = {"Cardinal": 0, "Fijo": 0, "Mutable": 0}

    for name, pid in PLANET_IDS:
        pos, _ = swe.calc_ut(jd, pid, SWE_FLAGS)
        lon_deg = pos[0] % 360.0
        speed = pos[3]
        retrograde = speed < 0 and name not in ("Sol", "Luna")
        s_info = longitude_to_sign_info(lon_deg)
        p_meta = PLANETS_META[name]
        sign_data = get_sign_by_index(s_info["sign_index"])
        dignity = get_essential_dignity(name, s_info["sign"])

        house_num = None
        house_area = None
        if not time_unknown and cusps:
            house_num = _assign_house(lon_deg, cusps, asc_sign_idx, effective_house_system)
            house_area = HOUSES_META[house_num - 1]["area"]
            houses_list[house_num - 1]["planets_in_house"].append(name)

        # Count elements/modalities for the 10 main planets (exclude True Node)
        if name != "Nodo Norte":
            elements_count[s_info["element"]] += 1
            modalities_count[s_info["modality"]] += 1

        if name == "Sol":
            specific_meaning = sign_data["sun_meaning"]
        elif name == "Luna":
            specific_meaning = sign_data["moon_meaning"]
        else:
            specific_meaning = (
                f"{name} en {s_info['sign']} expresa su función ({p_meta['question'].lower()}) "
                f"a través de un estilo de {s_info['element'].lower()} {s_info['modality'].lower()}: "
                f"{sign_data['summary'].lower()}"
            )

        planets.append(
            {
                "name": name,
                "id": p_meta["id"],
                "glyph": p_meta["glyph"],
                "category": p_meta["category"],
                "longitude": s_info["longitude"],
                "sign": s_info["sign"],
                "sign_id": s_info["sign_id"],
                "sign_glyph": s_info["glyph"],
                "element": s_info["element"],
                "modality": s_info["modality"],
                "degree_in_sign": s_info["degree_in_sign"],
                "formatted": s_info["formatted"],
                "short_formatted": s_info["short_formatted"],
                "speed": round(speed, 4),
                "retrograde": retrograde,
                "house": house_num,
                "house_area": house_area,
                "dignity": dignity,
                "question": p_meta["question"],
                "astronomy": p_meta["astronomy"],
                "plain_meaning": p_meta["plain_meaning"],
                "extended_meaning": p_meta.get("extended_meaning", ""),
                "sign_extended_meaning": sign_data.get("extended_meaning", ""),
                "in_sign_reading": specific_meaning,
                "retrograde_note": p_meta["retrograde_note"],
                "retrograde_natal_vs_transit": p_meta.get("retrograde_natal_vs_transit", ""),
                "reflection": sign_data["reflection"],
                "sources": resolve_sources(p_meta["sources"]),
            }
        )

    # Sect (Day vs Night chart — Hellenistic tradition)
    sect = None
    sun_p = next(p for p in planets if p["name"] == "Sol")
    moon_p = next(p for p in planets if p["name"] == "Luna")
    if asc_lon is not None:
        is_day = ((sun_p["longitude"] - asc_lon) % 360.0) >= 180.0
        sect = {
            "type": "Diurna" if is_day else "Nocturna",
            "explanation": (
                "El Sol estaba sobre el horizonte al nacer (carta diurna): según la tradición helenística, "
                "el Sol, Júpiter y Saturno expresan sus cualidades de forma más directa."
                if is_day
                else "El Sol estaba bajo el horizonte al nacer (carta nocturna): según la tradición helenística, "
                "la Luna, Venus y Marte adquieren especial protagonismo y fluidez."
            ),
            "sources": resolve_sources(["VAL-175", "BREN-2017"]),
        }

    # Aspects
    aspects = compute_aspects(planets)

    # Balance summary
    dominant_element = max(elements_count.items(), key=lambda kv: kv[1])[0]
    least_element = min(elements_count.items(), key=lambda kv: kv[1])[0]
    dominant_modality = max(modalities_count.items(), key=lambda kv: kv[1])[0]

    balance = {
        "elements": {
            k: {
                "count": v,
                "pct": round(v / 10 * 100),
                "description": ELEMENTS_META[k]["description"],
            }
            for k, v in elements_count.items()
        },
        "modalities": {
            k: {
                "count": v,
                "pct": round(v / 10 * 100),
                "description": MODALITIES_META[k]["description"],
            }
            for k, v in modalities_count.items()
        },
        "dominant_element": dominant_element,
        "dominant_element_note": ELEMENTS_META[dominant_element]["excess"],
        "least_element": least_element,
        "least_element_note": ELEMENTS_META[least_element]["low"],
        "dominant_modality": dominant_modality,
        "dominant_modality_note": MODALITIES_META[dominant_modality]["description"],
        "sources": resolve_sources(["PTO-150", "ARR-1975"]),
    }

    # Big Three synthesis for non-specialists
    big_three = {
        "sun": {
            "title": f"Sol en {sun_p['sign']}",
            "subtitle": "Tu núcleo vital y dirección",
            "position": sun_p["formatted"],
            "house": sun_p["house"],
            "reading": sun_p["in_sign_reading"],
            "extended_meaning": sun_p["sign_extended_meaning"],
            "reflection": sun_p["reflection"],
            "sources": resolve_sources(["SWISS", "PTO-150", "RUD-1936"]),
        },
        "moon": {
            "title": f"Luna en {moon_p['sign']}",
            "subtitle": "Tu mundo emocional y refugio",
            "position": moon_p["formatted"],
            "house": moon_p["house"],
            "reading": moon_p["in_sign_reading"],
            "extended_meaning": moon_p["sign_extended_meaning"],
            "reflection": moon_p["reflection"],
            "sources": resolve_sources(["SWISS", "PTO-150", "ARR-1975"]),
        },
        "ascendant": (
            {
                "title": f"Ascendente en {angles['ascendant']['sign']}",
                "subtitle": "Tu manera de entrar en escena",
                "position": angles["ascendant"]["formatted"],
                "house": 1,
                "reading": angles["ascendant"]["plain_meaning"],
                "extended_meaning": get_sign_by_index(angles["ascendant"]["sign_index"]).get("extended_meaning", ""),
                "reflection": angles["ascendant"]["reflection"],
                "sources": resolve_sources(["SWISS", "VAL-175", "BREN-2017"]),
            }
            if angles
            else {
                "title": "Ascendente no calculado",
                "subtitle": "Requiere hora exacta de nacimiento",
                "position": "Hora desconocida",
                "house": None,
                "reading": (
                    "El Ascendente cambia de signo cada ~2 horas. Por honestidad metodológica no lo "
                    "suponemos cuando falta la hora exacta: tu Sol, Luna, planetas y aspectos siguen "
                    "siendo totalmente válidos (la Luna puede variar hasta ±6° en 12 horas)."
                ),
                "extended_meaning": "",
                "reflection": "Si encuentras tu hora aproximada en tu partida de nacimiento, podrás añadirla luego para desbloquear Ascendente y Casas.",
                "sources": resolve_sources(["SWISS", "BREN-2017"]),
            }
        ),
    }

    moon_phase = calculate_moon_phase(sun_p["longitude"], moon_p["longitude"])

    return {
        "meta": {
            "date": date_str,
            "time": None if time_unknown else time_str,
            "time_unknown": time_unknown,
            "city": city_name,
            "lat": round(lat, 4),
            "lon": round(lon, 4),
            "timezone": tz_name,
            "utc_datetime": utc_dt.strftime("%Y-%m-%d %H:%M UTC"),
            "utc_offset": utc_offset,
            "julian_day": round(jd, 6),
            "zodiac": "Tropical (occidental)",
            "house_system": effective_house_system,
            "house_system_label": (
                "Signos Enteros (Helenístico)"
                if effective_house_system == "whole_sign"
                else "Placidus (Cuadrantes moderno)"
            ),
            "house_note": house_note,
            "ephemeris_source": resolve_sources(["SWISS"])[0],
        },
        "big_three": big_three,
        "moon_phase": moon_phase,
        "sect": sect,
        "angles": angles,
        "planets": planets,
        "houses": houses_list,
        "aspects": aspects,
        "balance": balance,
    }


def calculate_sky_today(tz_name: str = "Europe/Madrid", lat: float = 40.4168, lon: float = -3.7038) -> dict:
    """Calculate the current sky right now: planetary positions, retrogrades, Moon phase, and sky aspects."""
    now_utc = datetime.now(timezone.utc)
    try:
        tz = ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        tz = timezone.utc
        tz_name = "UTC"

    now_local = now_utc.astimezone(tz)
    chart = calculate_natal_chart(
        date_str=now_local.strftime("%Y-%m-%d"),
        time_str=now_local.strftime("%H:%M"),
        lat=lat,
        lon=lon,
        tz_name=tz_name,
        city_name="Cielo actual",
        house_system="whole_sign",
        time_unknown=False,
    )
    retrogrades = [p for p in chart["planets"] if p["retrograde"] and p["name"] != "Nodo Norte"]
    return {
        "local_datetime": now_local.strftime("%Y-%m-%d %H:%M"),
        "utc_datetime": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "timezone": tz_name,
        "julian_day": chart["meta"]["julian_day"],
        "moon_phase": chart["moon_phase"],
        "planets": chart["planets"],
        "retrogrades": retrogrades,
        "sky_aspects": chart["aspects"][:10],
        "sources": resolve_sources(["SWISS", "HAN-1976"]),
    }


def calculate_personal_transits(natal_chart: dict, tz_name: str = "Europe/Madrid") -> dict:
    """Compare today's sky against a user's natal chart using tight, readable transit orbs."""
    sky = calculate_sky_today(tz_name=tz_name)
    # Use tighter orbs for transits (per Robert Hand, Planets in Transit: ~2-3° max for crisp reading)
    transit_bodies = [p for p in sky["planets"] if p["name"] != "Nodo Norte"]
    natal_bodies = [p for p in natal_chart["planets"] if p["name"] != "Nodo Norte"]

    raw_transits = compute_aspects(transit_bodies, natal_bodies, orb_scale=0.35)
    # Categorize rhythm (fast daily mood vs slow structural cycle)
    slow_set = {"Júpiter", "Saturno", "Urano", "Neptuno", "Plutón"}
    enriched = []
    for item in raw_transits[:14]:
        is_slow = item["planet_a"] in slow_set
        item["rhythm"] = "Ciclo largo (semanas/meses)" if is_slow else "Clima breve (horas/días)"
        item["is_slow"] = is_slow
        item["sources"] = resolve_sources(["SWISS", "HAN-1976"])
        enriched.append(item)

    return {
        "as_of_local": sky["local_datetime"],
        "as_of_utc": sky["utc_datetime"],
        "moon_phase": sky["moon_phase"],
        "active_retrogrades": sky["retrogrades"],
        "sky_planets": sky["planets"],
        "transits": enriched,
        "methodology_note": (
            "Los tránsitos comparan la posición real del cielo hoy con tu carta natal usando orbes "
            "estrictos (≤ 3°), siguiendo el criterio práctico de Robert Hand (Planets in Transit). "
            "Los planetas lentos señalan etapas de fondo; los rápidos, matices del día."
        ),
        "sources": resolve_sources(["SWISS", "HAN-1976"]),
    }


# ---------------------------------------------------------------------------
# Almanaque Vivo Permanente (lunaciones exactas, ingresos y estaciones 30d)
# ---------------------------------------------------------------------------

_INGRESS_PLANETS: list[tuple[str, int]] = [
    ("Sol", swe.SUN),
    ("Mercurio", swe.MERCURY),
    ("Venus", swe.VENUS),
    ("Marte", swe.MARS),
    ("Júpiter", swe.JUPITER),
    ("Saturno", swe.SATURN),
    ("Urano", swe.URANUS),
    ("Neptuno", swe.NEPTUNE),
    ("Plutón", swe.PLUTO),
]

_STATION_PLANETS: list[tuple[str, int]] = [p for p in _INGRESS_PLANETS if p[0] != "Sol"]


def _jd_to_utc_dt(jd: float) -> datetime:
    year, month, day, hour_float = swe.revjul(jd)
    base = datetime(year, month, day, tzinfo=timezone.utc)
    return base + timedelta(hours=hour_float)


def _calc_lon_speed(jd: float, pid: int) -> tuple[float, float]:
    pos, _ = swe.calc_ut(jd, pid, SWE_FLAGS)
    return pos[0] % 360.0, pos[3]


def _signed_elong_err(jd: float, target_deg: float) -> float:
    sun_lon, _ = _calc_lon_speed(jd, swe.SUN)
    moon_lon, _ = _calc_lon_speed(jd, swe.MOON)
    elong = (moon_lon - sun_lon) % 360.0
    return ((elong - target_deg + 180.0) % 360.0) - 180.0


def _find_upcoming_lunations(start_jd: float, days_ahead: int, tz: ZoneInfo | timezone) -> list[dict]:
    """Find exact New Moons (0°) and Full Moons (180°) in [start_jd, start_jd + days_ahead]."""
    step = 0.25  # 6 hours
    end_jd = start_jd + days_ahead
    events: list[dict] = []

    for ltype, target_deg, emoji in [
        ("Luna Nueva", 0.0, "🌑"),
        ("Luna Llena", 180.0, "🌕"),
    ]:
        guide = LUNATION_GUIDES[ltype]
        jd = start_jd
        prev_err = _signed_elong_err(jd, target_deg)
        while jd < end_jd:
            nxt = min(jd + step, end_jd)
            curr_err = _signed_elong_err(nxt, target_deg)
            if prev_err < 0.0 <= curr_err and (curr_err - prev_err) < 90.0:
                lo, hi = jd, nxt
                mid = (lo + hi) / 2.0
                for _ in range(40):
                    mid = (lo + hi) / 2.0
                    err_mid = _signed_elong_err(mid, target_deg)
                    if abs(err_mid) < 0.001:
                        break
                    if err_mid < 0.0:
                        lo = mid
                    else:
                        hi = mid
                moon_lon, _ = _calc_lon_speed(mid, swe.MOON)
                sun_lon, _ = _calc_lon_speed(mid, swe.SUN)
                moon_info = longitude_to_sign_info(moon_lon)
                sun_info = longitude_to_sign_info(sun_lon)
                utc_dt = _jd_to_utc_dt(mid)
                local_dt = utc_dt.astimezone(tz)
                events.append(
                    {
                        "type": ltype,
                        "emoji": emoji,
                        "julian_day": round(mid, 6),
                        "local_datetime": local_dt.strftime("%Y-%m-%d %H:%M"),
                        "local_date": local_dt.strftime("%Y-%m-%d"),
                        "utc_datetime": utc_dt.strftime("%Y-%m-%d %H:%M UTC"),
                        "sign": moon_info["sign"],
                        "sign_glyph": moon_info["glyph"],
                        "degree_in_sign": moon_info["degree_in_sign"],
                        "formatted": moon_info["formatted"],
                        "sun_formatted": sun_info["formatted"],
                        "note": build_lunation_note(ltype, moon_info["sign"]),
                        "guide_title": guide["title"],
                        "astronomy": guide["astronomy"],
                        "reflection_prompt": guide["reflection_prompt"],
                        "sources": guide["source_details"],
                    }
                )
            jd = nxt
            prev_err = curr_err

    events.sort(key=lambda item: item["julian_day"])
    return events


def _find_upcoming_ingresses(start_jd: float, days_ahead: int, tz: ZoneInfo | timezone) -> list[dict]:
    """Find planetary sign ingresses (Sun & Mercury–Pluto) in [start_jd, start_jd + days_ahead]."""
    step = 0.25  # 6 hours
    end_jd = start_jd + days_ahead
    ingresses: list[dict] = []

    for planet_name, pid in _INGRESS_PLANETS:
        p_meta = PLANETS_META[planet_name]
        guide = INGRESS_GUIDES.get(planet_name, {})
        jd = start_jd
        lon_prev, _ = _calc_lon_speed(jd, pid)
        sign_prev = int(lon_prev // 30)

        while jd < end_jd:
            nxt = min(jd + step, end_jd)
            lon_curr, _ = _calc_lon_speed(nxt, pid)
            sign_curr = int(lon_curr // 30)
            if sign_curr != sign_prev:
                lo, hi = jd, nxt
                for _ in range(32):
                    mid = (lo + hi) / 2.0
                    lon_mid, _ = _calc_lon_speed(mid, pid)
                    if int(lon_mid // 30) == sign_prev:
                        lo = mid
                    else:
                        hi = mid
                _, speed_at_ingress = _calc_lon_speed(hi, pid)
                is_retro_reentry = speed_at_ingress < 0.0
                from_sign = get_sign_by_index(sign_prev)["name"]
                to_sign_obj = get_sign_by_index(sign_curr)
                to_sign = to_sign_obj["name"]
                utc_dt = _jd_to_utc_dt(hi)
                local_dt = utc_dt.astimezone(tz)
                note = build_ingress_note(planet_name, to_sign)
                if is_retro_reentry:
                    note = (
                        f"Reingreso retrógrado (℞): {planet_name} vuelve temporalmente a {to_sign} "
                        f"para revisar temas recientes. {note}"
                    )
                ingresses.append(
                    {
                        "planet": planet_name,
                        "glyph": p_meta["glyph"],
                        "from_sign": from_sign,
                        "to_sign": to_sign,
                        "to_sign_glyph": to_sign_obj["glyph"],
                        "es_reingreso_retrogrado": is_retro_reentry,
                        "julian_day": round(hi, 6),
                        "local_datetime": local_dt.strftime("%Y-%m-%d %H:%M"),
                        "local_date": local_dt.strftime("%Y-%m-%d"),
                        "utc_datetime": utc_dt.strftime("%Y-%m-%d %H:%M UTC"),
                        "tempo": guide.get("tempo", ""),
                        "note": note,
                        "sources": guide.get("source_details", resolve_sources(["SWISS", "HAN-1976"])),
                    }
                )
            jd = nxt
            sign_prev = sign_curr

    ingresses.sort(key=lambda item: item["julian_day"])
    return ingresses


def _find_upcoming_stations(start_jd: float, days_ahead: int, tz: ZoneInfo | timezone) -> list[dict]:
    """Find retrograde and direct planetary stations (Mercury–Pluto) via speed sign changes."""
    step = 0.25  # 6 hours
    end_jd = start_jd + days_ahead
    stations: list[dict] = []

    for planet_name, pid in _STATION_PLANETS:
        p_meta = PLANETS_META[planet_name]
        jd = start_jd
        _, sp_prev = _calc_lon_speed(jd, pid)

        while jd < end_jd:
            nxt = min(jd + step, end_jd)
            _, sp_curr = _calc_lon_speed(nxt, pid)
            if (sp_prev > 0.0 and sp_curr <= 0.0) or (sp_prev < 0.0 and sp_curr >= 0.0):
                going_retro = sp_prev > 0.0
                lo, hi = jd, nxt
                mid = (lo + hi) / 2.0
                for _ in range(32):
                    mid = (lo + hi) / 2.0
                    _, sp_mid = _calc_lon_speed(mid, pid)
                    if abs(sp_mid) < 1e-5:
                        break
                    if (sp_mid > 0.0) == going_retro:
                        lo = mid
                    else:
                        hi = mid
                lon_st, _ = _calc_lon_speed(mid, pid)
                s_info = longitude_to_sign_info(lon_st)
                utc_dt = _jd_to_utc_dt(mid)
                local_dt = utc_dt.astimezone(tz)
                station_type = "retrograda" if going_retro else "directa"
                label = (
                    f"{planet_name} inicia retrogradación aparente (℞)"
                    if going_retro
                    else f"{planet_name} retoma movimiento directo"
                )
                note = (
                    f"Cambio aparente de dirección visto desde la Tierra en {s_info['formatted']}. "
                    f"{p_meta['retrograde_note']}"
                )
                stations.append(
                    {
                        "planet": planet_name,
                        "glyph": p_meta["glyph"],
                        "station_type": station_type,
                        "label": label,
                        "julian_day": round(mid, 6),
                        "local_datetime": local_dt.strftime("%Y-%m-%d %H:%M"),
                        "local_date": local_dt.strftime("%Y-%m-%d"),
                        "utc_datetime": utc_dt.strftime("%Y-%m-%d %H:%M UTC"),
                        "sign": s_info["sign"],
                        "formatted": s_info["formatted"],
                        "note": note,
                        "sources": resolve_sources(["SWISS", "HAN-1976"]),
                    }
                )
            jd = nxt
            sp_prev = sp_curr

    stations.sort(key=lambda item: item["julian_day"])
    return stations


def calculate_living_almanac(tz_name: str = "Europe/Madrid", days_ahead: int = 30) -> dict:
    """Compute the Living Astronomical Almanac with 20-min TTL memory cache."""
    days = max(7, min(int(days_ahead), 90))
    try:
        tz: ZoneInfo | timezone = ZoneInfo(tz_name)
        canonical_tz = tz_name
    except ZoneInfoNotFoundError:
        tz = timezone.utc
        canonical_tz = "UTC"

    now_utc = datetime.now(timezone.utc)
    cache_key = (now_utc.strftime("%Y-%m-%d"), canonical_tz, days)
    now_mono = time.monotonic()
    cached = _ALMANAC_CACHE.get(cache_key)
    if cached and (now_mono - cached[0]) < _ALMANAC_CACHE_TTL_SECONDS:
        return cached[1]

    sky_today = calculate_sky_today(tz_name=canonical_tz)
    sun_p = next(p for p in sky_today["planets"] if p["name"] == "Sol")
    season_essay = SIGN_SEASON_ESSAYS[sun_p["sign"]]
    solar_season = {
        "sign": sun_p["sign"],
        "glyph": sun_p["sign_glyph"],
        "formatted": sun_p["formatted"],
        "element": sun_p["element"],
        "modality": sun_p["modality"],
        **season_essay,
    }

    # Filter sky aspects to crisp orbs (≤ 3.5°)
    tight_sky_aspects = [
        asp for asp in sky_today["sky_aspects"] if asp["orb"] <= 3.5
    ]

    utc_hour = now_utc.hour + now_utc.minute / 60.0 + now_utc.second / 3600.0
    start_jd = swe.julday(now_utc.year, now_utc.month, now_utc.day, utc_hour)

    lunations = _find_upcoming_lunations(start_jd, days, tz)
    ingresses = _find_upcoming_ingresses(start_jd, days, tz)
    stations = _find_upcoming_stations(start_jd, days, tz)

    almanac = {
        "generated_at_utc": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "timezone": canonical_tz,
        "days_ahead": days,
        "sky_today": sky_today,
        "solar_season": solar_season,
        "sky_aspects": tight_sky_aspects,
        "retrogrades": sky_today["retrogrades"],
        "lunations": lunations,
        "ingresses": ingresses,
        "stations": stations,
        "living_pillars": LIVING_ALMANAC_PILLARS,
        "sources": resolve_sources(["SWISS", "PTO-150", "HAN-1976", "RUD-1936"]),
    }

    _ALMANAC_CACHE[cache_key] = (now_mono, almanac)
    return almanac


# ---------------------------------------------------------------------------
# Sinastría Educativa (sin porcentajes deterministas)
# ---------------------------------------------------------------------------

_OUTER_GENERATIONAL = {"Urano", "Neptuno", "Plutón"}

_SYNASTRY_CONVERSATION_PROMPTS: dict[str, str] = {
    "Conjunción": "¿Cómo pueden coordinar esta intensidad compartida para sumarse energía sin pisarse terreno?",
    "Sextil": "¿Qué actividad, proyecto o conversación cotidiana aprovecha mejor esta afinidad natural?",
    "Trígono": "¿Qué disfrutan hacer juntos sin esfuerzo y cómo pueden cuidarlo para no darlo por sentado?",
    "Cuadratura": "¿Dónde sienten ritmos o deseos distintos y qué acuerdo práctico respeta a ambas partes?",
    "Oposición": "¿Qué cualidad del otro te complementa —o te hace de espejo— y cómo encontrar un punto medio sereno?",
}


def calculate_synastry(
    chart_a: dict,
    chart_b: dict,
    label_a: str = "Persona A",
    label_b: str = "Persona B",
) -> dict:
    """Compare two natal charts constructively without deterministic compatibility scores."""
    name_a = (label_a or "Persona A").strip() or "Persona A"
    name_b = (label_b or "Persona B").strip() or "Persona B"

    bodies_a = [p for p in chart_a["planets"] if p["name"] != "Nodo Norte"]
    bodies_b = [p for p in chart_b["planets"] if p["name"] != "Nodo Norte"]
    raw_aspects = compute_aspects(bodies_a, bodies_b, orb_scale=0.55)

    unknown_a = bool(chart_a["meta"].get("time_unknown"))
    unknown_b = bool(chart_b["meta"].get("time_unknown"))

    verb_map = {
        "Conjunción": "se funde e intensifica junto a",
        "Sextil": "coopera y abre diálogo con",
        "Cuadratura": "desafía creativamente a",
        "Trígono": "fluye con armonía junto a",
        "Oposición": "se refleja y polariza frente a",
    }

    fluidez_apoyo: list[dict] = []
    fusion_intensidad: list[dict] = []
    dialogo_reto: list[dict] = []
    generational_aspects: list[dict] = []

    for asp in raw_aspects:
        p1 = asp["planet_a"]
        p2 = asp["planet_b"]
        is_generational = p1 in _OUTER_GENERATIONAL and p2 in _OUTER_GENERATIONAL
        moon_approx = (unknown_a and p1 == "Luna") or (unknown_b and p2 == "Luna")
        verb = verb_map.get(asp["aspect"], "se relaciona con")

        enriched = {
            **asp,
            "is_generational": is_generational,
            "moon_approximate": moon_approx,
            "moon_note": "aproximado (±6° sin hora exacta)" if moon_approx else None,
            "summary": f"{p1} de {name_a} {verb} {p2} de {name_b}.",
            "conversation_prompt": _SYNASTRY_CONVERSATION_PROMPTS.get(
                asp["aspect"],
                "¿Qué conversación honesta les ayudaría a comprender mejor esta dinámica?",
            ),
            "sources": resolve_sources(["SWISS", "PTO-150", "RUD-1936", "GRE-1976"]),
        }

        if is_generational:
            generational_aspects.append(enriched)
            continue

        if asp["aspect"] in ("Trígono", "Sextil"):
            fluidez_apoyo.append(enriched)
        elif asp["aspect"] == "Conjunción":
            fusion_intensidad.append(enriched)
        else:
            dialogo_reto.append(enriched)

    el_a = chart_a["balance"]["dominant_element"]
    el_b = chart_b["balance"]["dominant_element"]
    element_synthesis = build_synastry_summary(
        el_a=el_a,
        el_b=el_b,
        harmonic_count=len(fluidez_apoyo),
        dynamic_count=len(dialogo_reto),
    )

    return {
        "person_a": {
            "label": name_a,
            "date": chart_a["meta"]["date"],
            "time": chart_a["meta"]["time"],
            "time_unknown": unknown_a,
            "city": chart_a["meta"]["city"],
            "sun": chart_a["big_three"]["sun"]["position"],
            "moon": chart_a["big_three"]["moon"]["position"],
            "ascendant": chart_a["big_three"]["ascendant"]["position"],
            "dominant_element": el_a,
            "dominant_modality": chart_a["balance"]["dominant_modality"],
        },
        "person_b": {
            "label": name_b,
            "date": chart_b["meta"]["date"],
            "time": chart_b["meta"]["time"],
            "time_unknown": unknown_b,
            "city": chart_b["meta"]["city"],
            "sun": chart_b["big_three"]["sun"]["position"],
            "moon": chart_b["big_three"]["moon"]["position"],
            "ascendant": chart_b["big_three"]["ascendant"]["position"],
            "dominant_element": el_b,
            "dominant_modality": chart_b["balance"]["dominant_modality"],
        },
        "element_synthesis": element_synthesis,
        "groups": {
            "fluidez_apoyo": {
                "title": "Fluidez y apoyo",
                "subtitle": "Trígonos y sextiles: afinidades espontáneas y cooperación natural.",
                "items": fluidez_apoyo,
            },
            "fusion_intensidad": {
                "title": "Fusión e intensidad",
                "subtitle": "Conjunciones: áreas donde sus energías se potencian y se amplifican mutuamente.",
                "items": fusion_intensidad,
            },
            "dialogo_reto": {
                "title": "Diálogo y reto creativo",
                "subtitle": "Cuadraturas y oposiciones: contrastes de ritmo que invitan a escuchar y negociar.",
                "items": dialogo_reto,
            },
        },
        "total_personal_aspects": len(fluidez_apoyo) + len(fusion_intensidad) + len(dialogo_reto),
        "generational_aspects_count": len(generational_aspects),
        "generational_note": (
            f"Se excluyeron {len(generational_aspects)} aspectos entre planetas transpersonales "
            "(Urano, Neptuno y Plutón entre sí) porque reflejan una misma generación y no dinámicas personales."
            if generational_aspects
            else "No se detectaron aspectos puramente generacionales entre planetas transpersonales."
        ),
        "epistemological_note": (
            "Enfoque educativo y humanista: AstroLab Open no calcula porcentajes de «compatibilidad» "
            "porque ninguna fórmula astrológica puede predecir la calidad de un vínculo. Esta comparación "
            "propone preguntas de diálogo basadas en contrastes y afinidades simbólicas."
        ),
        "sources": resolve_sources(["RUD-1936", "GRE-1976", "EPIST-FORER"]),
    }


# ---------------------------------------------------------------------------
# Calculadora de Retornos y Ciclos Vitales (Saturno, Júpiter y Nodos Lunares)
# ---------------------------------------------------------------------------

def _signed_lon_diff(lon: float, target_lon: float) -> float:
    """Return signed shortest angular difference (lon - target_lon) in [-180, +180)."""
    return ((lon - target_lon + 180.0) % 360.0) - 180.0


def _find_return_passes_in_window(
    pid: int,
    target_lon: float,
    start_jd: float,
    end_jd: float,
    step_days: float,
    birth_jd: float,
    tz: ZoneInfo | timezone,
) -> list[dict]:
    """Find all exact conjunction passes of body `pid` over `target_lon` within [start_jd, end_jd]."""
    passes: list[dict] = []
    jd = start_jd
    lon_prev, _ = _calc_lon_speed(jd, pid)
    err_prev = _signed_lon_diff(lon_prev, target_lon)

    while jd < end_jd:
        nxt = min(jd + step_days, end_jd)
        lon_curr, _ = _calc_lon_speed(nxt, pid)
        err_curr = _signed_lon_diff(lon_curr, target_lon)

        crossed = (
            ((err_prev < 0.0 <= err_curr) or (err_prev > 0.0 >= err_curr))
            and abs(err_curr - err_prev) < 90.0
        )
        if crossed:
            lo, hi = jd, nxt
            lo_err = err_prev
            mid = (lo + hi) / 2.0
            for _ in range(38):
                mid = (lo + hi) / 2.0
                lon_mid, _ = _calc_lon_speed(mid, pid)
                mid_err = _signed_lon_diff(lon_mid, target_lon)
                if abs(mid_err) < 0.001:
                    break
                if (lo_err < 0.0 and mid_err < 0.0) or (lo_err > 0.0 and mid_err > 0.0):
                    lo = mid
                    lo_err = mid_err
                else:
                    hi = mid

            # Deduplicate passes within 2 days of an existing pass
            if not passes or abs(mid - passes[-1]["julian_day"]) > 2.0:
                lon_exact, speed_exact = _calc_lon_speed(mid, pid)
                utc_dt = _jd_to_utc_dt(mid)
                local_dt = utc_dt.astimezone(tz)
                s_info = longitude_to_sign_info(lon_exact)
                passes.append(
                    {
                        "julian_day": round(mid, 6),
                        "local_date": local_dt.strftime("%Y-%m-%d"),
                        "local_datetime": local_dt.strftime("%Y-%m-%d %H:%M"),
                        "utc_datetime": utc_dt.strftime("%Y-%m-%d %H:%M UTC"),
                        "age_years": round((mid - birth_jd) / 365.2425, 1),
                        "is_retrograde_pass": speed_exact < 0.0,
                        "formatted": s_info["formatted"],
                    }
                )
        jd = nxt
        err_prev = err_curr

    return passes


def _classify_return_status(passes: list[dict], now_jd: float) -> tuple[str, float]:
    first_jd = passes[0]["julian_day"]
    last_jd = passes[-1]["julian_day"]
    if (first_jd - 120.0) <= now_jd <= (last_jd + 120.0):
        status = "activo"
    elif last_jd < now_jd:
        status = "pasado"
    else:
        status = "próximo"
    years_from_now = round((first_jd - now_jd) / 365.2425, 1)
    return status, years_from_now


def _build_return_event(
    occurrence: int,
    label: str,
    passes: list[dict],
    now_jd: float,
) -> dict | None:
    if not passes:
        return None
    status, years_from_now = _classify_return_status(passes, now_jd)
    primary = passes[0]
    return {
        "occurrence": occurrence,
        "label": label,
        "primary_date": primary["local_date"],
        "primary_utc": primary["utc_datetime"],
        "age_years": primary["age_years"],
        "status": status,
        "years_from_now": years_from_now,
        "passes_count": len(passes),
        "passes": passes,
    }


def calculate_life_cycles(natal_chart: dict) -> dict:
    """Calculate exact dates of Saturn Returns (~29.5y & ~59y), Jupiter Returns (~11.86y),
    and Lunar Node Returns (~18.6y) using Swiss Ephemeris bisection, paired with LIFE_CYCLE_GUIDES.
    """
    meta = natal_chart["meta"]
    birth_jd = float(meta["julian_day"])
    tz_name = meta.get("timezone") or "UTC"
    try:
        tz: ZoneInfo | timezone = ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        tz = timezone.utc
        tz_name = "UTC"

    now_utc = datetime.now(timezone.utc)
    now_hour = now_utc.hour + now_utc.minute / 60.0 + now_utc.second / 3600.0
    now_jd = swe.julday(now_utc.year, now_utc.month, now_utc.day, now_hour)
    current_age = round((now_jd - birth_jd) / 365.2425, 1)

    planets_by_name = {p["name"]: p for p in natal_chart["planets"]}
    saturn_natal = planets_by_name["Saturno"]
    jupiter_natal = planets_by_name["Júpiter"]
    node_natal = planets_by_name["Nodo Norte"]

    # 1. Saturn Returns (1st ~29.46y and 2nd ~58.92y)
    saturn_returns: list[dict] = []
    for occ, approx_yr, title_label in [
        (1, 29.46, "1.º Retorno de Saturno"),
        (2, 58.92, "2.º Retorno de Saturno"),
    ]:
        win_start = birth_jd + (approx_yr - 2.2) * 365.2425
        win_end = birth_jd + (approx_yr + 2.2) * 365.2425
        passes = _find_return_passes_in_window(
            swe.SATURN, saturn_natal["longitude"], win_start, win_end, 10.0, birth_jd, tz
        )
        ev = _build_return_event(occ, title_label, passes, now_jd)
        if ev:
            saturn_returns.append(ev)

    # 2. Jupiter Returns (~11.862y each — up to 7 cycles ~83y, highlighting closest/upcoming)
    jupiter_returns: list[dict] = []
    for occ in range(1, 8):
        approx_yr = occ * 11.862
        win_start = birth_jd + (approx_yr - 1.3) * 365.2425
        win_end = birth_jd + (approx_yr + 1.3) * 365.2425
        passes = _find_return_passes_in_window(
            swe.JUPITER, jupiter_natal["longitude"], win_start, win_end, 8.0, birth_jd, tz
        )
        ev = _build_return_event(occ, f"{occ}.º Retorno de Júpiter", passes, now_jd)
        if ev:
            jupiter_returns.append(ev)

    jupiter_highlight = None
    if jupiter_returns:
        upcoming_jup = [r for r in jupiter_returns if r["status"] in ("activo", "próximo")]
        jupiter_highlight = upcoming_jup[0] if upcoming_jup else jupiter_returns[-1]

    # 3. Lunar Node Returns (~18.613y each — 1st ~18.6y, 2nd ~37.2y, 3rd ~55.8y, 4th ~74.4y)
    node_returns: list[dict] = []
    for occ in range(1, 5):
        approx_yr = occ * 18.613
        win_start = birth_jd + (approx_yr - 1.1) * 365.2425
        win_end = birth_jd + (approx_yr + 1.1) * 365.2425
        passes = _find_return_passes_in_window(
            swe.TRUE_NODE, node_natal["longitude"], win_start, win_end, 5.0, birth_jd, tz
        )
        ev = _build_return_event(occ, f"{occ}.º Retorno Nodal", passes, now_jd)
        if ev:
            node_returns.append(ev)

    node_highlight = None
    if node_returns:
        upcoming_nod = [r for r in node_returns if r["status"] in ("activo", "próximo")]
        node_highlight = upcoming_nod[0] if upcoming_nod else node_returns[-1]

    return {
        "birth_date": meta["date"],
        "city": meta["city"],
        "timezone": tz_name,
        "as_of_utc": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "current_age_years": current_age,
        "cycles": {
            "saturno": {
                "planet": "Saturno",
                "glyph": saturn_natal["glyph"],
                "natal_position": saturn_natal["formatted"],
                "natal_longitude": saturn_natal["longitude"],
                "natal_house": saturn_natal.get("house"),
                "returns": saturn_returns,
                "guide": LIFE_CYCLE_GUIDES["retorno_saturno"],
            },
            "jupiter": {
                "planet": "Júpiter",
                "glyph": jupiter_natal["glyph"],
                "natal_position": jupiter_natal["formatted"],
                "natal_longitude": jupiter_natal["longitude"],
                "natal_house": jupiter_natal.get("house"),
                "highlighted_return": jupiter_highlight,
                "returns": jupiter_returns,
                "guide": LIFE_CYCLE_GUIDES["retorno_jupiter"],
            },
            "nodos_lunares": {
                "planet": "Nodos Lunares",
                "glyph": node_natal["glyph"],
                "natal_position": node_natal["formatted"],
                "natal_longitude": node_natal["longitude"],
                "natal_house": node_natal.get("house"),
                "highlighted_return": node_highlight,
                "returns": node_returns,
                "guide": LIFE_CYCLE_GUIDES["retorno_nodos"],
            },
        },
        "methodology_note": (
            "Las fechas exactas de cada retorno se calculan mediante bisección numérica sobre efemérides "
            "Swiss Ephemeris (precisión < 0,001°). Debido a las retrogradaciones aparentes, un mismo retorno "
            "puede cruzar tu grado natal entre una y tres veces a lo largo de varios meses."
        ),
        "sources": resolve_sources(["SWISS", "IAU-NASA", "GRE-1976", "HAN-1976", "BRA-1992", "RUD-1936"]),
    }
