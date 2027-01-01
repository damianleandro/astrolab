"""Backend FastAPI de AstroLab Open.

Sirve tanto la aplicación web editorial de uso personal (`/`) como la API REST
para cálculos astronómicos (Swiss Ephemeris), comparación multi-escuela (Occidental,
Védica Jyotish, China BaZi), Tarot reflexivo, glosario, fuentes bibliográficas,
perfiles personales y diario de auditoría histórica en SQLite.
"""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from src.agents.transit_writer_agent import write_transit_analysis
from src.core.astro_engine import (
    calculate_life_cycles,
    calculate_living_almanac,
    calculate_natal_chart,
    calculate_personal_transits,
    calculate_sky_today,
    calculate_synastry,
    calculate_upcoming_transits,
    compare_house_systems,
)
from src.core.cities import geocode_city, search_cities
from src.core.db import (
    create_prediction,
    create_profile,
    delete_prediction,
    delete_profile,
    get_audit_stats,
    init_db,
    list_predictions,
    list_profiles,
    verify_prediction,
)
from src.core.knowledge_base import get_atlas_catalog, get_glossary
from src.core.schools_engine import calculate_chinese_bazi, calculate_vedic_jyotish
from src.core.sources import get_source, list_sources, resolve_sources
from src.core.tarot_data import (
    build_personal_tarot_profile,
    draw_personal_tarot,
    draw_tarot,
    list_all_major_arcana,
)

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"

app = FastAPI(
    title="AstroLab Open — Atlas Astrológico Personal",
    description=(
        "Aplicación web personal para personas no especialistas con cálculos astronómicos "
        "verificables (Swiss Ephemeris) y explicaciones astrológicas con fuentes claras."
    ),
    version="2.2.0",
)

init_db()

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# --- Modelos Pydantic ---

class CartaRequest(BaseModel):
    nombre: str = Field(default="", max_length=80)
    fecha: str | None = Field(default=None, description="Fecha local AAAA-MM-DD")
    hora: str | None = Field(default="12:00", description="Hora local HH:MM")
    hora_desconocida: bool = Field(default=False)
    ciudad: str = Field(default="Madrid, España")
    lat: float | None = Field(default=None)
    lon: float | None = Field(default=None)
    timezone: str | None = Field(default=None)
    sistema_casas: Literal["whole_sign", "placidus"] = Field(default="whole_sign")
    incluir_escuelas: bool = Field(default=True)
    incluir_transitos: bool = Field(default=True)
    # Compatibilidad con el contrato original v0.1
    anio: int | None = Field(default=None)
    mes: int | None = Field(default=None)
    dia: int | None = Field(default=None)
    hora_utc: float | None = Field(default=None)


class TransitWriteRequest(CartaRequest):
    forzar_actualizacion: bool = Field(default=False)


class TransitCalendarRequest(CartaRequest):
    dias: int = Field(default=14, ge=1, le=30)


class PersonalTarotRequest(BaseModel):
    cantidad: int = Field(default=3, ge=1, le=5)
    invertidas: bool = Field(default=True)
    intencion: str = Field(default="", max_length=240)
    nombre: str = Field(default="", max_length=80)
    fecha: str | None = Field(default=None)
    hora: str | None = Field(default="12:00")
    hora_desconocida: bool = Field(default=False)
    ciudad: str = Field(default="")
    lat: float | None = Field(default=None)
    lon: float | None = Field(default=None)
    timezone: str | None = Field(default=None)
    sistema_casas: Literal["whole_sign", "placidus"] = Field(default="whole_sign")


class ProfileCreateRequest(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=80)
    fecha: str = Field(..., min_length=8, max_length=10)
    hora: str | None = Field(default="12:00")
    hora_desconocida: bool = Field(default=False)
    ciudad: str = Field(default="Madrid, España", max_length=120)
    lat: float = Field(default=40.4168, ge=-90.0, le=90.0)
    lon: float = Field(default=-3.7038, ge=-180.0, le=180.0)
    timezone: str = Field(default="Europe/Madrid", max_length=64)
    sistema_casas: Literal["whole_sign", "placidus"] = Field(default="whole_sign")
    notas: str = Field(default="", max_length=400)


class JournalCreateRequest(BaseModel):
    escuela: Literal["occidental", "vedica", "china_bazi", "tarot", "control_azar"] = "occidental"
    evento_astronomico: str | None = Field(default=None, max_length=160)
    categoria: Literal["personal", "vinculos", "trabajo", "creatividad", "bienestar", "general"] = "personal"
    enunciado_es: str = Field(..., min_length=4, max_length=500)
    ventana_inicio: str | None = None
    ventana_fin: str | None = None
    crear_control_pareado: bool = Field(default=True)


class JournalVerifyRequest(BaseModel):
    resultado_verificado: int = Field(..., ge=0, le=1)
    puntaje_usuario: int | None = Field(default=None, ge=1, le=5)
    notas_verificacion: str | None = Field(default=None, max_length=500)


class SynastryPersonRequest(BaseModel):
    nombre: str = Field(default="Persona", max_length=80)
    fecha: str = Field(..., min_length=8, max_length=10, description="Fecha local AAAA-MM-DD")
    hora: str | None = Field(default="12:00", description="Hora local HH:MM")
    hora_desconocida: bool = Field(default=False)
    ciudad: str = Field(default="Madrid, España", max_length=120)
    lat: float | None = Field(default=None)
    lon: float | None = Field(default=None)
    timezone: str | None = Field(default=None)


class SynastryRequest(BaseModel):
    persona_a: SynastryPersonRequest
    persona_b: SynastryPersonRequest


def _resolve_location(
    ciudad: str,
    lat: float | None,
    lon: float | None,
    tz_name: str | None,
) -> tuple[str, float, float, str]:
    """Resolve city coordinates and timezone via manual coords, local catalog, or global Open-Meteo geocoding."""
    clean_city = (ciudad or "").strip()
    if lat is not None and lon is not None and tz_name:
        return clean_city or f"{lat:.4f}, {lon:.4f}", lat, lon, tz_name.strip()

    matched = geocode_city(clean_city) if clean_city else None
    if matched:
        resolved_lat = matched["lat"] if lat is None else lat
        resolved_lon = matched["lon"] if lon is None else lon
        resolved_tz = (tz_name or "").strip() or matched["tz"]
        resolved_city = matched.get("display_name") or (
            f"{matched['name']}, {matched['country']}" if matched.get("country") else matched["name"]
        )
        return resolved_city, resolved_lat, resolved_lon, resolved_tz

    raise HTTPException(
        status_code=400,
        detail=(
            f"No encontramos la ciudad '{clean_city or '(vacía)'}' ni en el catálogo local ni en la "
            "geocodificación global. Verifica el nombre o ingresa latitud, longitud y zona horaria "
            "directamente en «Coordenadas y zona horaria»."
        ),
    )


# --- Rutas Frontend ---

@app.get("/", include_in_schema=False)
def serve_index():
    index_path = STATIC_DIR / "index.html"
    if not index_path.exists():
        return {"status": "ok", "proyecto": "AstroLab Open", "version": "2.0.0"}
    return FileResponse(index_path)


@app.get("/favicon.ico", include_in_schema=False)
def serve_favicon():
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>"
        "<circle cx='16' cy='16' r='14' fill='#FAF7F2' stroke='#946326' stroke-width='2'/>"
        "<circle cx='16' cy='16' r='3.5' fill='#946326'/>"
        "</svg>"
    )
    return Response(content=svg, media_type="image/svg+xml")


# --- Rutas API ---

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "proyecto": "AstroLab Open",
        "version": "2.2.0",
        "efemerides": "Swiss Ephemeris (pyswisseph)",
    }


@app.get("/api/ciudades")
def get_ciudades(q: str = Query(default="", max_length=80), limit: int = Query(default=15, ge=1, le=80)):
    return {"ciudades": search_cities(q, limit=limit)}


@app.get("/api/geocodificar")
def geocodificar_ciudad(q: str = Query(..., min_length=2, max_length=120)):
    result = geocode_city(q)
    if not result:
        raise HTTPException(
            status_code=404,
            detail=(
                f"No encontramos coordenadas para '{q.strip()}'. "
                "Prueba añadir el país (ej. 'Tandil, Argentina') o introduce latitud, longitud y zona horaria manualmente."
            ),
        )
    return {"encontrado": True, "ciudad": result, **result}


@app.post("/api/carta")
def calcular_carta(req: CartaRequest):
    # Resolver compatibilidad con v0.1 (anio/mes/dia/hora_utc)
    fecha = req.fecha
    hora = req.hora
    tz_name = req.timezone
    lat = req.lat
    lon = req.lon
    ciudad = req.ciudad

    if not fecha and req.anio and req.mes and req.dia:
        fecha = f"{req.anio:04d}-{req.mes:02d}-{req.dia:02d}"
        if req.hora_utc is not None:
            h = int(req.hora_utc) % 24
            m = int(round((req.hora_utc - int(req.hora_utc)) * 60)) % 60
            hora = f"{h:02d}:{m:02d}"
        tz_name = tz_name or "UTC"

    if not fecha:
        raise HTTPException(status_code=400, detail="Debes indicar una fecha de nacimiento (AAAA-MM-DD).")

    ciudad, lat, lon, tz_name = _resolve_location(ciudad, lat, lon, tz_name)

    try:
        natal = calculate_natal_chart(
            date_str=fecha,
            time_str=hora,
            lat=lat,
            lon=lon,
            tz_name=tz_name,
            city_name=ciudad,
            house_system=req.sistema_casas,
            time_unknown=req.hora_desconocida,
        )
        result: dict = {"carta_natal": natal}
        if req.incluir_escuelas:
            result["escuelas"] = {
                "vedica": calculate_vedic_jyotish(
                    fecha, hora, lat, lon, tz_name, time_unknown=req.hora_desconocida
                ),
                "china_bazi": calculate_chinese_bazi(
                    fecha, hora, tz_name, time_unknown=req.hora_desconocida
                ),
            }
        if req.incluir_transitos:
            result["transitos_hoy"] = calculate_personal_transits(natal, tz_name=tz_name)
        result["tarot_personal"] = build_personal_tarot_profile(
            date_str=fecha,
            natal_chart=natal,
            name=req.nombre,
        )
        return result
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/cielo-hoy")
def obtener_cielo_hoy(
    tz: str = Query(default="Europe/Madrid", max_length=64),
    lat: float = Query(default=40.4168, ge=-90.0, le=90.0),
    lon: float = Query(default=-3.7038, ge=-180.0, le=180.0),
):
    return calculate_sky_today(tz_name=tz, lat=lat, lon=lon)


@app.get("/api/almanaque")
def obtener_almanaque(
    tz: str = Query(default="Europe/Madrid", max_length=64),
    dias: int = Query(default=30, ge=7, le=90),
):
    return calculate_living_almanac(tz_name=tz, days_ahead=dias)


@app.get("/api/atlas")
def obtener_atlas():
    return get_atlas_catalog()


@app.post("/api/sinastria")
def calcular_sinastria(req: SynastryRequest):
    city_a, lat_a, lon_a, tz_a = _resolve_location(
        req.persona_a.ciudad, req.persona_a.lat, req.persona_a.lon, req.persona_a.timezone
    )
    city_b, lat_b, lon_b, tz_b = _resolve_location(
        req.persona_b.ciudad, req.persona_b.lat, req.persona_b.lon, req.persona_b.timezone
    )
    try:
        chart_a = calculate_natal_chart(
            date_str=req.persona_a.fecha,
            time_str=req.persona_a.hora,
            lat=lat_a,
            lon=lon_a,
            tz_name=tz_a,
            city_name=city_a,
            house_system="whole_sign",
            time_unknown=req.persona_a.hora_desconocida,
        )
        chart_b = calculate_natal_chart(
            date_str=req.persona_b.fecha,
            time_str=req.persona_b.hora,
            lat=lat_b,
            lon=lon_b,
            tz_name=tz_b,
            city_name=city_b,
            house_system="whole_sign",
            time_unknown=req.persona_b.hora_desconocida,
        )
        return calculate_synastry(
            chart_a,
            chart_b,
            label_a=req.persona_a.nombre or "Persona A",
            label_b=req.persona_b.nombre or "Persona B",
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/ciclos-vitales")
def calcular_ciclos_vitales(req: CartaRequest):
    fecha = req.fecha
    hora = req.hora
    tz_name = req.timezone
    lat = req.lat
    lon = req.lon
    ciudad = req.ciudad

    if not fecha and req.anio and req.mes and req.dia:
        fecha = f"{req.anio:04d}-{req.mes:02d}-{req.dia:02d}"
        if req.hora_utc is not None:
            h = int(req.hora_utc) % 24
            m = int(round((req.hora_utc - int(req.hora_utc)) * 60)) % 60
            hora = f"{h:02d}:{m:02d}"
        tz_name = tz_name or "UTC"

    if not fecha:
        raise HTTPException(status_code=400, detail="Debes indicar una fecha de nacimiento (AAAA-MM-DD).")

    ciudad, lat, lon, tz_name = _resolve_location(ciudad, lat, lon, tz_name)

    try:
        natal = calculate_natal_chart(
            date_str=fecha,
            time_str=hora,
            lat=lat,
            lon=lon,
            tz_name=tz_name,
            city_name=ciudad,
            house_system=req.sistema_casas,
            time_unknown=req.hora_desconocida,
        )
        return calculate_life_cycles(natal)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


def _extract_birth_params(req: CartaRequest) -> tuple[str, str | None, str, float, float, str]:
    """Extract normalized birth date/time and resolved coordinates/timezone from CartaRequest."""
    fecha = req.fecha
    hora = req.hora
    tz_name = req.timezone
    lat = req.lat
    lon = req.lon
    ciudad = req.ciudad

    if not fecha and req.anio and req.mes and req.dia:
        fecha = f"{req.anio:04d}-{req.mes:02d}-{req.dia:02d}"
        if req.hora_utc is not None:
            h = int(req.hora_utc) % 24
            m = int(round((req.hora_utc - int(req.hora_utc)) * 60)) % 60
            hora = f"{h:02d}:{m:02d}"
        tz_name = tz_name or "UTC"

    if not fecha:
        raise HTTPException(status_code=400, detail="Debes indicar una fecha de nacimiento (AAAA-MM-DD).")

    ciudad, lat, lon, tz_name = _resolve_location(ciudad, lat, lon, tz_name)
    return fecha, hora, ciudad, lat, lon, tz_name


@app.post("/api/transitos/redactar")
def redactar_transitos_hoy(req: TransitWriteRequest):
    fecha, hora, ciudad, lat, lon, tz_name = _extract_birth_params(req)
    try:
        natal = calculate_natal_chart(
            date_str=fecha,
            time_str=hora,
            lat=lat,
            lon=lon,
            tz_name=tz_name,
            city_name=ciudad,
            house_system=req.sistema_casas,
            time_unknown=req.hora_desconocida,
        )
        transits = calculate_personal_transits(natal, tz_name=tz_name)
        return write_transit_analysis(
            natal,
            transits,
            person_name=req.nombre,
            force_refresh=req.forzar_actualizacion,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/transitos/calendario")
def calendario_transitos_personales(req: TransitCalendarRequest):
    fecha, hora, ciudad, lat, lon, tz_name = _extract_birth_params(req)
    try:
        natal = calculate_natal_chart(
            date_str=fecha,
            time_str=hora,
            lat=lat,
            lon=lon,
            tz_name=tz_name,
            city_name=ciudad,
            house_system=req.sistema_casas,
            time_unknown=req.hora_desconocida,
        )
        return calculate_upcoming_transits(natal, tz_name=tz_name, days=req.dias)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/casas/comparar")
def comparar_sistemas_casas(req: CartaRequest):
    if req.hora_desconocida or not req.hora:
        raise HTTPException(
            status_code=400,
            detail=(
                "Para comparar Signos Enteros vs. Placidus necesitas indicar tu hora de nacimiento: "
                "las casas astrológicas dependen de la rotación diaria de la Tierra."
            ),
        )
    fecha, hora, ciudad, lat, lon, tz_name = _extract_birth_params(req)
    try:
        return compare_house_systems(
            date_str=fecha,
            time_str=hora,
            lat=lat,
            lon=lon,
            tz_name=tz_name,
            city_name=ciudad,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/tarot/galeria")
def obtener_tarot_galeria():
    cartas = list_all_major_arcana()
    return {
        "total": len(cartas),
        "deck": "Arcanos Mayores (Tradición Rider-Waite-Smith)",
        "approach_note": (
            "Galería completa de los 22 Arcanos Mayores ilustrados como lenguaje simbólico reflexivo "
            "(Waite & Pamela Colman Smith, 1910; Rachel Pollack, 1980; Jodorowsky & Costa, 2004)."
        ),
        "cartas": cartas,
        "sources": resolve_sources(["WAI-1910", "POL-1980", "JOD-2004", "EPIST-FORER"]),
    }


@app.post("/api/tarot/personal")
def obtener_tarot_personal(req: PersonalTarotRequest):
    natal = None
    transits = None
    if req.fecha:
        try:
            city_val = req.ciudad.strip() or "Madrid, España"
            ciudad, lat, lon, tz_name = _resolve_location(city_val, req.lat, req.lon, req.timezone)
            natal = calculate_natal_chart(
                date_str=req.fecha,
                time_str=req.hora,
                lat=lat,
                lon=lon,
                tz_name=tz_name,
                city_name=ciudad,
                house_system=req.sistema_casas,
                time_unknown=req.hora_desconocida,
            )
            transits = calculate_personal_transits(natal, tz_name=tz_name)
        except HTTPException:
            # If city couldn't be resolved, still personalize via birth date & name
            natal = None
            transits = None
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    return draw_personal_tarot(
        count=req.cantidad,
        allow_reversed=req.invertidas,
        natal_chart=natal,
        transits_data=transits,
        person_name=req.nombre,
        birth_date=req.fecha,
        intention=req.intencion,
    )


@app.get("/api/tarot/{cantidad}")
def obtener_tarot(cantidad: int = 3, invertidas: bool = Query(default=True)):
    if cantidad < 1 or cantidad > 5:
        raise HTTPException(status_code=400, detail="Puedes sacar entre 1 y 5 cartas por tirada.")
    return draw_tarot(count=cantidad, allow_reversed=invertidas)


@app.get("/api/glosario")
def obtener_glosario(q: str = Query(default="", max_length=80)):
    return {"terminos": get_glossary(q)}


@app.get("/api/fuentes")
def obtener_fuentes():
    return {"fuentes": list_sources()}


@app.get("/api/fuentes/{source_id}")
def obtener_fuente(source_id: str):
    src = get_source(source_id)
    if not src:
        raise HTTPException(status_code=404, detail="Fuente bibliográfica no encontrada.")
    return src


# --- Perfiles personales ---

@app.get("/api/perfiles")
def api_list_profiles():
    return {"perfiles": list_profiles()}


@app.post("/api/perfiles", status_code=201)
def api_create_profile(req: ProfileCreateRequest):
    # Validar que la fecha/hora/timezone sean válidas antes de guardar
    try:
        calculate_natal_chart(
            date_str=req.fecha,
            time_str=req.hora,
            lat=req.lat,
            lon=req.lon,
            tz_name=req.timezone,
            city_name=req.ciudad,
            house_system=req.sistema_casas,
            time_unknown=req.hora_desconocida,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"perfil": create_profile(req.model_dump())}


@app.delete("/api/perfiles/{profile_id}")
def api_delete_profile(profile_id: int):
    if not delete_profile(profile_id):
        raise HTTPException(status_code=404, detail="Perfil no encontrado.")
    return {"eliminado": True, "id": profile_id}


# --- Diario y Auditoría Personal ---

@app.get("/api/diario")
def api_list_journal(limit: int = Query(default=50, ge=1, le=200)):
    return {
        "registros": list_predictions(limit=limit),
        "estadisticas": get_audit_stats(),
    }


@app.post("/api/diario", status_code=201)
def api_create_journal(req: JournalCreateRequest):
    created = create_prediction(
        req.model_dump(),
        create_control_pair=req.crear_control_pareado and req.escuela != "control_azar",
    )
    return {
        **created,
        "estadisticas": get_audit_stats(),
    }


@app.patch("/api/diario/{prediction_id}")
def api_verify_journal(prediction_id: int, req: JournalVerifyRequest):
    try:
        updated = verify_prediction(
            prediction_id=prediction_id,
            resultado_verificado=req.resultado_verificado,
            puntaje_usuario=req.puntaje_usuario,
            notas_verificacion=req.notas_verificacion,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not updated:
        raise HTTPException(status_code=404, detail="Registro no encontrado.")
    return {"registro": updated, "estadisticas": get_audit_stats()}


@app.delete("/api/diario/{prediction_id}")
def api_delete_journal(prediction_id: int):
    if not delete_prediction(prediction_id):
        raise HTTPException(status_code=404, detail="Registro no encontrado.")
    return {"eliminado": True, "id": prediction_id, "estadisticas": get_audit_stats()}
