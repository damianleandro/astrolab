"""Agente Redactor de Tránsitos de AstroLab Open (Gemini Helium / Interactions API + fallback editorial).

Analiza los tránsitos reales calculados por Swiss Ephemeris para una carta natal concreta
y redacta una lectura cálida, clara, práctica y rigurosa en español para personas no
especialistas, separando siempre el dato astronómico verificable de la reflexión simbólica.

Características técnicas:
- Usa `google-genai` >= 3.8.0 con Interactions API (`client.interactions.create`),
  `model="gemini-helium"`, `store=False` y `response_format` JSON con esquema estricto.
- Inicialización perezosa del cliente con `http_options={"timeout": 25_000}` y selección
  segura de credenciales (`GEMINI_API_KEY_2_RAW` y luego `GEMINI_API_KEY`), sin imprimir ni
  registrar claves.
- Caché en memoria con TTL de 30 minutos y soporte de `force_refresh=True`.
- Fallback editorial determinista (`_build_local_editorial_analysis`) que garantiza la misma
  estructura y nivel de personalización si falta la clave, el SDK o hay un error de red/cuota.
"""

from __future__ import annotations

import copy
import json
import os
import re
import threading
import time
from datetime import datetime, timezone
from typing import Any

from src.core.knowledge_base import HOUSES_META
from src.core.sources import resolve_sources

DEFAULT_MODEL = "gemini-helium"
DEFAULT_SOURCE_IDS: list[str] = ["SWISS", "HAN-1976", "BRA-1992", "GRE-1976", "EPIST-FORER"]

_CACHE: dict[tuple[str, str, str, tuple[tuple[str, str, str, float], ...]], tuple[float, dict[str, Any]]] = {}
_CACHE_LOCK = threading.Lock()
_CACHE_TTL_SECONDS = 30 * 60
_CACHE_MAX_ENTRIES = 256

_GEMINI_TIMEOUT_MS = 25_000

_SLOW_PLANETS = {"Júpiter", "Saturno", "Urano", "Neptuno", "Plutón"}

_PLANET_DURATION_ESTIMATE: dict[str, str] = {
    "Luna": "unas pocas horas (aprox. 4–8 horas en su punto más perceptible)",
    "Mercurio": "entre 2 y 4 días (algo más si entra en bucle retrógrado)",
    "Venus": "entre 3 y 5 días",
    "Sol": "alrededor de 3 a 5 días",
    "Marte": "entre 1 y 2 semanas",
    "Júpiter": "varias semanas (y puede repetirse si retrograda sobre el mismo grado)",
    "Saturno": "varios meses como ciclo de fondo y maduración",
    "Urano": "varios meses, a menudo en tres pasos por movimiento retrógrado",
    "Neptuno": "muchos meses, con influencia sutil y gradual",
    "Plutón": "un ciclo profundo de uno a dos años por pasos sucesivos",
}

_PLANET_PLAIN_THEMES: dict[str, str] = {
    "Sol": "vitalidad, foco consciente y propósito diario",
    "Luna": "pulso emocional, sensibilidad y necesidad de cuidado",
    "Mercurio": "mente, conversaciones, acuerdos y organización",
    "Venus": "vínculos, disfrute, valores y armonía cotidiana",
    "Marte": "empuje, iniciativa, límites y gestión de la energía física",
    "Júpiter": "expansión, aprendizaje, confianza y apertura de horizontes",
    "Saturno": "estructura, responsabilidad, paciencia y consolidación real",
    "Urano": "cambios inesperados, autenticidad e innovación práctica",
    "Neptuno": "imaginación, empatía, intuición y necesidad de claridad",
    "Plutón": "transformación profunda, verdad interior y renovación de raíz",
}

_ASPECT_PLAIN_GUIDE: dict[str, dict[str, str]] = {
    "Conjunción": {
        "dinamica": "fusión e intensificación directa (0°)",
        "efecto": "concentra ambos temas en un mismo foco: lo que se activa se nota con nitidez y pide presencia consciente",
        "consejo": "elige una sola prioridad concreta ligada a este tema en lugar de dispersarte",
    },
    "Sextil": {
        "dinamica": "cooperación y ventana de oportunidad (60°)",
        "efecto": "abre una puerta amable que responde muy bien cuando das el primer paso por iniciativa propia",
        "consejo": "aprovecha el buen tono del día para iniciar una conversación o dar un paso pendiente",
    },
    "Cuadratura": {
        "dinamica": "fricción constructiva y punto de ajuste (90°)",
        "efecto": "pone en evidencia un desajuste que ya existía para que puedas corregirlo con acción realista",
        "consejo": "transforma cualquier impaciencia en un ajuste concreto y evita decisiones reactivas",
    },
    "Trígono": {
        "dinamica": "fluidez y respaldo natural (120°)",
        "efecto": "facilita que las piezas encajen con menos esfuerzo y que confíes mejor en tu criterio",
        "consejo": "usa esta fluidez para avanzar en algo valioso en vez de dejarlo pasar por comodidad",
    },
    "Oposición": {
        "dinamica": "espejo y búsqueda de equilibrio (180°)",
        "efecto": "muestra dos polos complementarios —a menudo a través de otras personas— para integrarlos sin extremos",
        "consejo": "escucha el punto de vista ajeno como información útil antes de tomar postura definitiva",
    },
}

TRANSIT_ANALYSIS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "headline": {
            "type": "string",
            "description": "Titular claro, cálido y específico del momento actual en una sola frase.",
        },
        "panorama_general": {
            "type": "string",
            "description": (
                "Exactamente dos párrafos claros separados por doble salto de línea explicando "
                "el clima general de hoy para esta persona concreta."
            ),
        },
        "transito_protagonista": {
            "type": "object",
            "properties": {
                "titulo": {
                    "type": "string",
                    "description": "Título breve y comprensible del tránsito más importante de hoy.",
                },
                "explicacion": {
                    "type": "string",
                    "description": (
                        "Explicación profunda en lenguaje sencillo sin jerga sin traducir, "
                        "aclarando si el aspecto es aplicativo o separativo y si el planeta es rápido o lento."
                    ),
                },
                "casa_y_ritmo": {
                    "type": "string",
                    "description": (
                        "Qué área de vida (casa natal activada si hay hora) y cuánto dura aproximadamente "
                        "el tránsito según la velocidad del planeta."
                    ),
                },
            },
            "required": ["titulo", "explicacion", "casa_y_ritmo"],
        },
        "consejos_practicos": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Exactamente 3 sugerencias cotidianas concretas, realistas y no fatalistas.",
        },
        "pregunta_del_dia": {
            "type": "string",
            "description": "Una sola pregunta reflexiva personal conectada con el clima de hoy.",
        },
        "aviso_transparencia": {
            "type": "string",
            "description": (
                "Aclaración honesta que distingue los cálculos astronómicos verificables de Swiss Ephemeris "
                "de la reflexión simbólica inspirada en la tradición astrológica."
            ),
        },
    },
    "required": [
        "headline",
        "panorama_general",
        "transito_protagonista",
        "consejos_practicos",
        "pregunta_del_dia",
        "aviso_transparencia",
    ],
}

SYSTEM_INSTRUCTION = """
Eres el Agente Redactor de Tránsitos de AstroLab Open. Tu tarea es traducir datos
astronómicos reales calculados con Swiss Ephemeris en una lectura editorial en español
cálida, clara, empática, práctica y rigurosa para personas no especialistas.

Principios obligatorios:
1. FIDELIDAD ASTRONÓMICA ABSOLUTA: Nunca inventes grados, signos, casas, retrogradaciones,
   fases lunares ni aspectos que no figuren explícitamente en el JSON de entrada. Si la hora
   de nacimiento es desconocida y no hay casas natales, indícalo con naturalidad sin inventar casas.
2. LENGUAJE HUMANO SIN JERGA CRÍPTICA: Cada vez que menciones un término técnico (conjunción,
   cuadratura, trígono, sextil, oposición, orbe, retrógrado, aplicativo o separativo), explícalo
   en el mismo texto en palabras cotidianas.
3. RITMO Y FASE DEL ASPECTO: Distingue siempre entre planetas rápidos (clima breve de horas o días)
   y planetas lentos (ciclos de fondo de semanas o meses), y explica qué implica que el aspecto
   sea aplicativo (acercándose al punto exacto, energía en ascenso) o separativo (alejándose del
   punto exacto, energía de integración).
4. MARCO BIBLIOGRÁFICO Y NO FATALISMO: Apóyate en el enfoque humanista y de ciclos de Robert Hand
   (Planets in Transit), Bernadette Brady (Predictive Astrology) y Liz Greene (astrología psicológica).
   Jamás uses tono determinista, alarmista ni adivinatorio; ofrece agencia personal y consejos
   cotidianos concretos.
5. TRANSPARENCIA EPISTEMOLÓGICA: En `aviso_transparencia`, deja claro qué parte proviene del
   cálculo astronómico verificable (Swiss Ephemeris) y qué parte es reflexión simbólica e
   interpretativa (en línea con el pensamiento crítico de Forer/Carlson).
6. FORMATO ESTRICTO: Devuelve exclusivamente un objeto JSON válido que cumpla el esquema pedido,
   con `panorama_general` compuesto por 2 párrafos bien redactados y `consejos_practicos` con
   exactamente 3 sugerencias accionables.
""".strip()


def _strip_code_fences(text: str) -> str:
    cleaned = text.strip()
    match = re.match(r"^```(?:json)?\s*(.*?)\s*```$", cleaned, flags=re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else cleaned


def _angular_separation(lon_a: float, lon_b: float) -> float:
    return abs((lon_a - lon_b + 180.0) % 360.0 - 180.0)


def _compute_aspect_phase(
    transit_lon: float | None,
    transit_speed: float | None,
    natal_lon: float | None,
    aspect_angle: float,
) -> str:
    """Determine astronomically if a transit aspect is applying or separating."""
    if transit_lon is None or transit_speed is None or natal_lon is None:
        return "exacto/estacionario"
    if abs(transit_speed) < 1e-6:
        return "estacionario"
    dt_days = 0.01  # ~14.4 minutos hacia adelante
    orb_now = abs(_angular_separation(transit_lon, natal_lon) - aspect_angle)
    future_lon = (transit_lon + transit_speed * dt_days) % 360.0
    orb_next = abs(_angular_separation(future_lon, natal_lon) - aspect_angle)
    return "aplicativo" if orb_next < orb_now else "separativo"


def _build_cache_key(
    natal_chart: dict[str, Any],
    transits_data: dict[str, Any],
    person_name: str,
) -> tuple[str, str, str, tuple[tuple[str, str, str, float], ...]]:
    meta = natal_chart.get("meta") or {}
    birth_date = str(meta.get("date") or "")
    as_of_utc = str(transits_data.get("as_of_utc") or "")
    utc_day = as_of_utc[:10] if len(as_of_utc) >= 10 else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    normalized_name = (person_name or "").strip()

    top_transits = (transits_data.get("transits") or [])[:5]
    top_sig = tuple(
        (
            str(item.get("planet_a") or ""),
            str(item.get("aspect") or ""),
            str(item.get("planet_b") or ""),
            round(float(item.get("orb", 0.0)), 1),
        )
        for item in top_transits
    )
    return (birth_date, utc_day, normalized_name, top_sig)


def _extract_structured_context(
    natal_chart: dict[str, Any],
    transits_data: dict[str, Any],
    person_name: str,
) -> dict[str, Any]:
    """Build a compact, strictly factual astronomical payload from Swiss Ephemeris outputs."""
    meta = natal_chart.get("meta") or {}
    big_three = natal_chart.get("big_three") or {}
    balance = natal_chart.get("balance") or {}
    sect = natal_chart.get("sect")

    natal_planets_by_name = {
        p.get("name"): p for p in (natal_chart.get("planets") or []) if isinstance(p, dict)
    }
    sky_planets_by_name = {
        p.get("name"): p for p in (transits_data.get("sky_planets") or []) if isinstance(p, dict)
    }

    sun_natal = natal_planets_by_name.get("Sol", {})
    moon_natal = natal_planets_by_name.get("Luna", {})
    angles = natal_chart.get("angles") or {}
    asc_info = angles.get("ascendant") if isinstance(angles, dict) else None

    enriched_transits: list[dict[str, Any]] = []
    for item in (transits_data.get("transits") or [])[:6]:
        p_a = str(item.get("planet_a") or "")
        p_b = str(item.get("planet_b") or "")
        aspect = str(item.get("aspect") or "")
        angle = float(item.get("angle", 0.0))
        orb = round(float(item.get("orb", 0.0)), 2)

        sky_p = sky_planets_by_name.get(p_a, {})
        nat_p = natal_planets_by_name.get(p_b, {})

        phase = _compute_aspect_phase(
            sky_p.get("longitude"),
            sky_p.get("speed"),
            nat_p.get("longitude"),
            angle,
        )
        is_slow = bool(item.get("is_slow", p_a in _SLOW_PLANETS))
        house_num = nat_p.get("house")
        house_area = nat_p.get("house_area")
        if house_num and not house_area and 1 <= int(house_num) <= 12:
            house_area = HOUSES_META[int(house_num) - 1]["area"]

        enriched_transits.append(
            {
                "planeta_en_transito": p_a,
                "posicion_transito": sky_p.get("formatted", ""),
                "signo_transito": sky_p.get("sign", ""),
                "transito_retrogrado": bool(sky_p.get("retrograde", False)),
                "aspecto": aspect,
                "angulo_exacto_objetivo": angle,
                "orbe_grados": orb,
                "exactitud_pct": item.get("exactness_pct"),
                "fase_aspecto": phase,
                "naturaleza": item.get("nature", ""),
                "planeta_natal": p_b,
                "posicion_natal": nat_p.get("formatted", ""),
                "signo_natal": nat_p.get("sign", ""),
                "casa_natal_activada": house_num,
                "area_casa_natal": house_area,
                "es_planeta_lento": is_slow,
                "ritmo": item.get(
                    "rhythm",
                    "Ciclo largo (semanas/meses)" if is_slow else "Clima breve (horas/días)",
                ),
                "duracion_estimada": _PLANET_DURATION_ESTIMATE.get(p_a, "varios días o semanas"),
            }
        )

    moon_phase = transits_data.get("moon_phase") or {}
    retrogrades = [
        {
            "planeta": r.get("name", ""),
            "posicion": r.get("formatted", ""),
            "signo": r.get("sign", ""),
        }
        for r in (transits_data.get("active_retrogrades") or [])
        if isinstance(r, dict)
    ]

    return {
        "nombre_persona": (person_name or "").strip() or None,
        "fecha_calculo_local": transits_data.get("as_of_local", ""),
        "fecha_calculo_utc": transits_data.get("as_of_utc", ""),
        "carta_natal": {
            "fecha_nacimiento": meta.get("date", ""),
            "hora_desconocida": bool(meta.get("time_unknown", False)),
            "sistema_casas": meta.get("house_system_label", ""),
            "sol_natal": {
                "signo": sun_natal.get("sign") or (big_three.get("sun") or {}).get("title", ""),
                "posicion": sun_natal.get("formatted", ""),
                "casa": sun_natal.get("house"),
                "area_casa": sun_natal.get("house_area"),
            },
            "luna_natal": {
                "signo": moon_natal.get("sign") or (big_three.get("moon") or {}).get("title", ""),
                "posicion": moon_natal.get("formatted", ""),
                "casa": moon_natal.get("house"),
                "area_casa": moon_natal.get("house_area"),
            },
            "ascendente": (
                {
                    "signo": asc_info.get("sign", ""),
                    "posicion": asc_info.get("formatted", ""),
                }
                if asc_info
                else None
            ),
            "elemento_dominante": balance.get("dominant_element", ""),
            "modalidad_dominante": balance.get("dominant_modality", ""),
            "secta": sect.get("type") if isinstance(sect, dict) else None,
        },
        "fase_lunar_hoy": {
            "nombre": moon_phase.get("name", ""),
            "iluminacion_pct": moon_phase.get("illumination_pct"),
            "elongacion_grados": moon_phase.get("elongation_deg"),
            "descripcion": moon_phase.get("description", ""),
        },
        "retrogradaciones_activas_hoy": retrogrades,
        "transitos_activos_ordenados_por_orbe": enriched_transits,
    }


def _select_protagonist_transit(enriched_transits: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Pick the most meaningful transit: tightest orb, giving slight priority to slow cycles when very tight."""
    if not enriched_transits:
        return None
    # Si hay un tránsito de planeta lento con orbe <= 1.2°, suele marcar la pauta estructural del momento;
    # en caso contrario, el de menor orbe exacto es el protagonista más nítido del día.
    tight_slow = [t for t in enriched_transits if t["es_planeta_lento"] and t["orbe_grados"] <= 1.2]
    if tight_slow:
        return min(tight_slow, key=lambda t: t["orbe_grados"])
    return min(enriched_transits, key=lambda t: t["orbe_grados"])


def _get_candidate_api_keys() -> list[str]:
    """Return deduplicated non-empty API keys in priority order without exposing values."""
    keys: list[str] = []
    for env_name in ("GEMINI_API_KEY_2_RAW", "GEMINI_API_KEY"):
        val = (os.environ.get(env_name) or "").strip()
        if val and val not in keys:
            keys.append(val)
    return keys


def _validate_model_payload(parsed: Any) -> dict[str, Any]:
    """Validate and normalize the JSON returned by Gemini to guarantee the exact output contract."""
    if not isinstance(parsed, dict):
        raise ValueError("Respuesta JSON no es un objeto.")

    headline = str(parsed.get("headline") or "").strip()
    panorama_general = str(parsed.get("panorama_general") or "").strip()
    pregunta_del_dia = str(parsed.get("pregunta_del_dia") or "").strip()
    aviso_transparencia = str(parsed.get("aviso_transparencia") or "").strip()

    protagonista_raw = parsed.get("transito_protagonista")
    if not isinstance(protagonista_raw, dict):
        raise ValueError("Falta transito_protagonista estructurado.")
    titulo = str(protagonista_raw.get("titulo") or "").strip()
    explicacion = str(protagonista_raw.get("explicacion") or "").strip()
    casa_y_ritmo = str(protagonista_raw.get("casa_y_ritmo") or "").strip()

    consejos_raw = parsed.get("consejos_practicos")
    if not isinstance(consejos_raw, list):
        raise ValueError("consejos_practicos no es una lista.")
    consejos = [str(item).strip() for item in consejos_raw if str(item).strip()][:3]

    if not all([headline, panorama_general, titulo, explicacion, casa_y_ritmo, pregunta_del_dia, aviso_transparencia]):
        raise ValueError("Uno o más campos obligatorios llegaron vacíos.")
    if len(consejos) < 3:
        raise ValueError("Se requieren exactamente 3 consejos prácticos.")

    return {
        "headline": headline,
        "panorama_general": panorama_general,
        "transito_protagonista": {
            "titulo": titulo,
            "explicacion": explicacion,
            "casa_y_ritmo": casa_y_ritmo,
        },
        "consejos_practicos": consejos,
        "pregunta_del_dia": pregunta_del_dia,
        "aviso_transparencia": aviso_transparencia,
    }


def _call_gemini_helium(context_payload: dict[str, Any]) -> dict[str, Any] | None:
    """Call Gemini Helium via google-genai Interactions API with structured JSON output."""
    api_keys = _get_candidate_api_keys()
    if not api_keys:
        return None

    try:
        from google import genai  # Lazy import so offline/keyless environments never fail
    except Exception:
        return None

    prompt = (
        f"{SYSTEM_INSTRUCTION}\n\n"
        "Redacta el análisis personalizado de tránsitos de hoy a partir EXCLUSIVAMENTE "
        "de los siguientes datos astronómicos calculados con Swiss Ephemeris. "
        "No inventes ningún grado, signo, casa ni aspecto fuera de este JSON.\n\n"
        f"{json.dumps(context_payload, ensure_ascii=False)}"
    )

    for api_key in api_keys:
        try:
            client = genai.Client(
                api_key=api_key,
                http_options={"timeout": _GEMINI_TIMEOUT_MS},
            )
            # Nota técnica: en `gemini-helium` sobre Interactions API, combinar simultáneamente
            # `system_instruction` y `response_format` JSON con esquema puede provocar esperas
            # largas en servidor; incluir `SYSTEM_INSTRUCTION` al inicio de `input` junto con
            # `thinking_level="minimal"` garantiza respuestas estructuradas rápidas (~4-6 s).
            interaction = client.interactions.create(
                model=DEFAULT_MODEL,
                input=prompt,
                store=False,
                generation_config={"thinking_level": "minimal"},
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": TRANSIT_ANALYSIS_SCHEMA,
                },
            )
            raw_text = (interaction.output_text or "").strip()
            if not raw_text:
                continue
            parsed = json.loads(_strip_code_fences(raw_text))
            return _validate_model_payload(parsed)
        except Exception:
            # Silencioso por diseño: intenta siguiente clave o cae al generador editorial local.
            continue

    return None


def _build_local_editorial_analysis(
    natal_chart: dict[str, Any],
    transits_data: dict[str, Any],
    person_name: str = "",
) -> dict[str, Any]:
    """Deterministic, high-quality editorial fallback grounded strictly in Swiss Ephemeris data."""
    ctx = _extract_structured_context(natal_chart, transits_data, person_name)
    name = ctx["nombre_persona"]
    saludo = f"{name}, " if name else ""
    para_persona = f"para {name}" if name else "para tu carta natal"

    natal = ctx["carta_natal"]
    sun_sign = natal["sol_natal"]["signo"] or "tu signo solar"
    moon_sign = natal["luna_natal"]["signo"] or "tu signo lunar"
    asc_info = natal["ascendente"]
    asc_text = f" y Ascendente en {asc_info['signo']}" if asc_info and asc_info.get("signo") else ""

    moon_phase = ctx["fase_lunar_hoy"]
    phase_name = moon_phase.get("nombre") or "ciclo lunar actual"
    illum = moon_phase.get("iluminacion_pct")
    illum_txt = f" ({illum}% de iluminación)" if illum is not None else ""

    retrogrades = ctx["retrogradaciones_activas_hoy"]
    if retrogrades:
        retro_names = ", ".join(f"{r['planeta']} en {r['signo']}" for r in retrogrades[:3])
        retro_sentence = (
            f"Además, el cielo mantiene en movimiento retrógrado aparente a {retro_names}, "
            "lo que invita a revisar detalles y no precipitar conclusiones donde convenga madurar una idea."
        )
    else:
        retro_sentence = (
            "Hoy no hay retrogradaciones activas destacadas en el cielo, lo que favorece un avance "
            "más directo y lineal en gestiones cotidianas."
        )

    transits = ctx["transitos_activos_ordenados_por_orbe"]
    protagonist = _select_protagonist_transit(transits)
    secondary = [t for t in transits if t is not protagonist][:2]

    if protagonist:
        p_a = protagonist["planeta_en_transito"]
        p_b = protagonist["planeta_natal"]
        aspect = protagonist["aspecto"]
        orb = protagonist["orbe_grados"]
        phase = protagonist["fase_aspecto"]
        is_slow = protagonist["es_planeta_lento"]
        pos_a = protagonist["posicion_transito"]
        pos_b = protagonist["posicion_natal"]
        house_num = protagonist["casa_natal_activada"]
        house_area = protagonist["area_casa_natal"]
        duration = protagonist["duracion_estimada"]

        aspect_guide = _ASPECT_PLAIN_GUIDE.get(
            aspect,
            {
                "dinamica": "diálogo simbólico activo",
                "efecto": "pone en conversación ambos principios de tu carta",
                "consejo": "observa con calma cómo se manifiesta este tema hoy",
            },
        )
        theme_a = _PLANET_PLAIN_THEMES.get(p_a, "la dinámica del planeta en tránsito")
        theme_b = _PLANET_PLAIN_THEMES.get(p_b, "ese punto sensible de tu carta natal")

        if phase == "aplicativo":
            phase_explain = (
                "Es un aspecto aplicativo (el planeta en tránsito se está acercando al punto exacto), "
                "por lo que su temática va ganando nitidez y conviene prepararse con intención."
            )
        elif phase == "separativo":
            phase_explain = (
                "Es un aspecto separativo (ya pasó su punto más exacto y comienza a abrirse), "
                "lo que suele sentirse como una etapa de asimilación, aprendizaje y cierre consciente."
            )
        else:
            phase_explain = (
                "Se encuentra prácticamente en su punto exacto, haciendo muy perceptible el mensaje "
                "de este contacto en el pulso del día."
            )

        rhythm_explain = (
            f"Al tratarse de {p_a} —un planeta lento—, no hablamos de un simple cambio de humor pasajero, "
            "sino de una etapa de fondo que madura paso a paso (en la línea de Robert Hand y Bernadette Brady)."
            if is_slow
            else f"Al tratarse de {p_a} —un planeta rápido—, actúa como un clima breve que ilumina "
            "el tono del día o de esta semana sin imponer cambios definitivos."
        )

        headline = (
            f"{saludo}{p_a} en {aspect.lower()} a tu {p_b} natal marca un día de "
            f"{aspect_guide['dinamica'].split('(')[0].strip()} bajo la {phase_name}."
        )
        headline = headline[0].upper() + headline[1:]

        secondary_note = ""
        if secondary:
            sec_parts = [
                f"{s['planeta_en_transito']} en {s['aspecto'].lower()} a tu {s['planeta_natal']} natal (orbe {s['orbe_grados']}°)"
                for s in secondary
            ]
            secondary_note = f" Como telón de fondo acompañan {', '.join(sec_parts)}, añadiendo matices complementarios al día."

        p1 = (
            f"Hoy el cielo {para_persona} —con Sol natal en {sun_sign}, Luna en {moon_sign}{asc_text}— "
            f"se mueve bajo una {phase_name}{illum_txt}. En términos prácticos, esta fase lunar "
            f"{(moon_phase.get('descripcion') or 'marca el ritmo emocional colectivo').rstrip('.').lower()}."
        )
        p2 = (
            f"El punto más preciso de tu jornada es {p_a} ({pos_a}) formando una {aspect.lower()} "
            f"a tu {p_b} natal ({pos_b}), con un orbe estrecho de {orb}° ({phase}). {retro_sentence}{secondary_note}"
        )
        panorama_general = f"{p1}\n\n{p2}"

        titulo_prot = f"{p_a} en {aspect.lower()} a tu {p_b} natal (orbe {orb}°)"
        explicacion_prot = (
            f"En lenguaje sencillo, una {aspect.lower()} representa {aspect_guide['dinamica']}: "
            f"{aspect_guide['efecto']}. Aquí se conectan la energía de {p_a} en tránsito ({theme_a}) "
            f"con tu {p_b} natal ({theme_b}). {phase_explain} {rhythm_explain} "
            f"Desde una lectura psicológica no fatalista (Liz Greene), este contacto no decide por ti: "
            f"solo te muestra qué conversación interna o externa merece atención hoy."
        )

        if house_num and house_area:
            casa_y_ritmo = (
                f"Activa tu Casa {house_num} natal ({house_area}), por lo que es probable que lo notes "
                f"en asuntos ligados a ese terreno. Ritmo: {protagonist['ritmo'].lower()}; duración "
                f"aproximada de esta ventana: {duration}."
            )
        else:
            casa_y_ritmo = (
                f"Como no hay hora de nacimiento exacta registrada, leemos este tránsito sin asignar "
                f"una casa natal específica, enfocándonos en el diálogo entre {p_a} y tu {p_b} natal. "
                f"Ritmo: {protagonist['ritmo'].lower()}; duración aproximada: {duration}."
            )

        consejos = [
            f"Enfoca el tránsito principal ({p_a}–{p_b}): {aspect_guide['consejo']}.",
            (
                f"Acompaña la {phase_name} cuidando tu estilo emocional de Luna en {moon_sign}: "
                "reserva un breve momento sin pantallas para ordenar tus prioridades reales del día."
            ),
            (
                f"Lleva este clima al área de tu Casa {house_num} ({house_area.lower()}) con una acción "
                "pequeña y medible antes de que termine la jornada."
                if house_num and house_area
                else "Anota en una línea qué situación concreta de hoy resuena con este tema y compruébalo en unos días sin sacar conclusiones apresuradas."
            ),
        ]

        pregunta = (
            f"Si usas este contacto de {p_a} con tu {p_b} natal como un recordatorio constructivo"
            f"{f' en tu área de {house_area.lower()}' if house_area else ''}, "
            "¿qué ajuste sencillo y honesto te daría más claridad hoy?"
        )
    else:
        headline = (
            f"{saludo}jornada de cielo sereno sin tránsitos estrechos, guiada por la {phase_name}."
        )
        headline = headline[0].upper() + headline[1:]

        p1 = (
            f"Hoy el cielo {para_persona} —con Sol natal en {sun_sign}, Luna en {moon_sign}{asc_text}— "
            f"no presenta aspectos de tránsito dentro del orbe estricto (≤ 3°). En la tradición de "
            "tránsitos de Robert Hand, estos días tranquilos son valiosos porque te devuelven el protagonismo "
            "sin presiones externas fuertes."
        )
        p2 = (
            f"La referencia principal de la jornada es la {phase_name}{illum_txt}, que "
            f"{(moon_phase.get('descripcion') or 'acompaña el ritmo general del mes lunar').rstrip('.').lower()}. "
            f"{retro_sentence}"
        )
        panorama_general = f"{p1}\n\n{p2}"

        titulo_prot = f"Clima lunar protagonista: {phase_name}{illum_txt}"
        explicacion_prot = (
            "Al no haber ningún planeta formando un aspecto exacto a tus posiciones natales dentro del "
            "orbe estricto de 3°, el protagonista es el ritmo del ciclo Sol–Luna de hoy. Es un momento "
            "propicio para consolidar hábitos propios de tu Sol en "
            f"{sun_sign} y atender el bienestar cotidiano de tu Luna en {moon_sign} sin urgencias."
        )
        casa_y_ritmo = (
            "Clima general sin activación puntual de una casa natal concreta. "
            "Ritmo breve: la fase lunar actual dura aproximadamente 2 a 3 días antes de cambiar de matiz."
        )
        consejos = [
            f"Aprovecha la calma astronómica de hoy para avanzar en una tarea pendiente a tu propio ritmo de Sol en {sun_sign}.",
            f"Sintoniza con la {phase_name}: dedica diez minutos a revisar qué funcionó bien esta semana y qué conviene simplificar.",
            "Descansa o cuida tu energía física y mental; los días sin tránsitos tensos son ideales para recargar margen.",
        ]
        pregunta = (
            f"Sin urgencias externas marcando el paso hoy, ¿a qué proyecto o vínculo le quieres "
            f"dedicar tu energía de forma voluntaria bajo esta {phase_name}?"
        )

    aviso_transparencia = (
        "Transparencia metodológica: las posiciones planetarias, grados, velocidades, retrogradaciones "
        "y la fase lunar están calculados matemáticamente con Swiss Ephemeris (SWISS). La interpretación "
        "en lenguaje cotidiano es una lectura simbólica y reflexiva inspirada en Robert Hand, Bernadette "
        "Brady y Liz Greene; no predice hechos inevitables ni sustituye tu criterio personal (Forer/Carlson)."
    )

    return {
        "mode": "editorial_local",
        "mode_label": "Síntesis editorial astronómica local",
        "headline": headline,
        "panorama_general": panorama_general,
        "transito_protagonista": {
            "titulo": titulo_prot,
            "explicacion": explicacion_prot,
            "casa_y_ritmo": casa_y_ritmo,
        },
        "consejos_practicos": consejos,
        "pregunta_del_dia": pregunta,
        "aviso_transparencia": aviso_transparencia,
        "sources": resolve_sources(DEFAULT_SOURCE_IDS),
        "cached": False,
    }


def write_transit_analysis(
    natal_chart: dict,
    transits_data: dict,
    person_name: str = "",
    force_refresh: bool = False,
) -> dict:
    """Generate a personalized, plain-Spanish transit reading via Gemini Helium with deterministic fallback.

    Args:
        natal_chart: Output dictionary from `calculate_natal_chart(...)`.
        transits_data: Output dictionary from `calculate_personal_transits(...)`.
        person_name: Optional first name or label to personalize the reading.
        force_refresh: If True, bypass the 30-minute in-memory cache and regenerate.

    Returns:
        Structured dictionary with `mode`, `mode_label`, `headline`, `panorama_general`,
        `transito_protagonista`, `consejos_practicos`, `pregunta_del_dia`,
        `aviso_transparencia`, `sources`, and `cached`.
    """
    cache_key = _build_cache_key(natal_chart, transits_data, person_name)
    now = time.monotonic()

    if not force_refresh:
        with _CACHE_LOCK:
            entry = _CACHE.get(cache_key)
            if entry is not None:
                ts, cached_payload = entry
                if (now - ts) < _CACHE_TTL_SECONDS:
                    result = copy.deepcopy(cached_payload)
                    result["cached"] = True
                    return result
                _CACHE.pop(cache_key, None)

    context_payload = _extract_structured_context(natal_chart, transits_data, person_name)
    llm_sections = _call_gemini_helium(context_payload)

    if llm_sections is not None:
        result: dict[str, Any] = {
            "mode": "gemini-helium",
            "mode_label": "Redactado en vivo por Agente Gemini Helium",
            "headline": llm_sections["headline"],
            "panorama_general": llm_sections["panorama_general"],
            "transito_protagonista": llm_sections["transito_protagonista"],
            "consejos_practicos": llm_sections["consejos_practicos"],
            "pregunta_del_dia": llm_sections["pregunta_del_dia"],
            "aviso_transparencia": llm_sections["aviso_transparencia"],
            "sources": resolve_sources(DEFAULT_SOURCE_IDS),
            "cached": False,
        }
    else:
        result = _build_local_editorial_analysis(
            natal_chart=natal_chart,
            transits_data=transits_data,
            person_name=person_name,
        )

    with _CACHE_LOCK:
        if len(_CACHE) >= _CACHE_MAX_ENTRIES:
            oldest_key = min(_CACHE.items(), key=lambda kv: kv[1][0])[0]
            _CACHE.pop(oldest_key, None)
        _CACHE[cache_key] = (time.monotonic(), copy.deepcopy(result))

    return result
