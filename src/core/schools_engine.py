"""Motor multi-escuela: Astrología Védica (Jyotish Sidéreo - Lahiri) y China (BaZi - Cuatro Pilares).

Responde a una de las mayores fuentes de confusión para no especialistas: por qué
su signo cambia entre escuelas (precesión de los equinoccios y calendarios solares)
y qué aporta cada tradición con sus fuentes primarias claras.
"""

from __future__ import annotations

import swisseph as swe

from src.core.astro_engine import SWE_FLAGS, format_dms, longitude_to_sign_info, parse_local_to_utc
from src.core.sources import resolve_sources

# 27 Nakshatras (Mansiones Lunares del Jyotish, 13°20' cada una)
NAKSHATRAS: list[dict] = [
    {"name": "Ashwini", "ruler": "Ketu", "symbol": "Cabeza de caballo", "theme": "Impulso veloz, iniciativa curativa y comienzo fresco."},
    {"name": "Bharani", "ruler": "Venus", "symbol": "Matriz / Yoni", "theme": "Gestación creativa, paciencia ante procesos intensos y responsabilidad."},
    {"name": "Krittika", "ruler": "Sol", "symbol": "Llama / Cuchilla", "theme": "Claridad cortante, coraje, purificación y determinación firme."},
    {"name": "Rohini", "ruler": "Luna", "symbol": "Carro / Brote fértil", "theme": "Fertilidad creativa, belleza sensorial, magnetismo y crecimiento estable."},
    {"name": "Mrigashira", "ruler": "Marte", "symbol": "Cabeza de ciervo", "theme": "Curiosidad incansable, exploración amable y búsqueda de conocimiento."},
    {"name": "Ardra", "ruler": "Rahu", "symbol": "Lágrima / Tormenta", "theme": "Renovación tras la tormenta, agudeza mental y lucidez emocional."},
    {"name": "Punarvasu", "ruler": "Júpiter", "symbol": "Carcaj de flechas", "theme": "Retorno de la luz, optimismo resiliente, hospitalidad y aprendizaje."},
    {"name": "Pushya", "ruler": "Saturno", "symbol": "Flor de loto / Ubre", "theme": "Nutrición serena, sentido de cuidado, disciplina amable y respaldo."},
    {"name": "Ashlesha", "ruler": "Mercurio", "symbol": "Serpiente enroscada", "theme": "Percepción penetrante, intuición estratégica y profundidad psicológica."},
    {"name": "Magha", "ruler": "Ketu", "symbol": "Trono real", "theme": "Dignidad, respeto por las raíces ancestrales y liderazgo noble."},
    {"name": "Purva Phalguni", "ruler": "Venus", "symbol": "Hamaca / Descanso", "theme": "Disfrute afectivo, calidez social, creatividad y arte de vivir."},
    {"name": "Uttara Phalguni", "ruler": "Sol", "symbol": "Cama / Alianza", "theme": "Compromiso confiable, amistad leal y servicio organizado."},
    {"name": "Hasta", "ruler": "Luna", "symbol": "Palma de la mano", "theme": "Destreza artesanal, ingenio práctico, humor y capacidad de concretar."},
    {"name": "Chitra", "ruler": "Marte", "symbol": "Perla brillante", "theme": "Sentido de diseño, estética luminosa y creación original."},
    {"name": "Swati", "ruler": "Rahu", "symbol": "Brote movido por el viento", "theme": "Independencia flexible, diplomacia, adaptabilidad y amor por la libertad."},
    {"name": "Vishakha", "ruler": "Júpiter", "symbol": "Arco triunfal", "theme": "Foco sostenido, ambición ética y capacidad de unir propósitos."},
    {"name": "Anuradha", "ruler": "Saturno", "symbol": "Flor de loto", "theme": "Devoción amistosa, constancia silenciosa y capacidad de florecer en entornos exigentes."},
    {"name": "Jyeshtha", "ruler": "Mercurio", "symbol": "Talismán / Sombrilla", "theme": "Protección madura, liderazgo responsable y agudeza para resolver crisis."},
    {"name": "Mula", "ruler": "Ketu", "symbol": "Haz de raíces", "theme": "Ir directo a la raíz de las cosas, honestidad filosófica y transformación."},
    {"name": "Purva Ashadha", "ruler": "Venus", "symbol": "Abanico / Corriente", "theme": "Convicción entusiasta, frescura creativa y fuerza persuasiva."},
    {"name": "Uttara Ashadha", "ruler": "Sol", "symbol": "Colmillo de elefante", "theme": "Integridad paciente, perseverancia y logros que resisten el tiempo."},
    {"name": "Shravana", "ruler": "Luna", "symbol": "Oreja / Tres huellas", "theme": "Escucha profunda, aprendizaje continuo y transmisión clara del saber."},
    {"name": "Dhanishta", "ruler": "Marte", "symbol": "Tambor / Flauta", "theme": "Sentido del ritmo, trabajo en red, dinamismo y abundancia práctica."},
    {"name": "Shatabhisha", "ruler": "Rahu", "symbol": "Círculo vacío", "theme": "Mirada independiente, vocación investigadora y sanación discreta."},
    {"name": "Purva Bhadrapada", "ruler": "Júpiter", "symbol": "Espada / Dos rostros", "theme": "Idealismo intenso, pensamiento original y visión transformadora."},
    {"name": "Uttara Bhadrapada", "ruler": "Saturno", "symbol": "Fondo del océano", "theme": "Sabiduría serena, compasión profunda y autocontrol equilibrado."},
    {"name": "Revati", "ruler": "Mercurio", "symbol": "Pez / Tambor de viaje", "theme": "Empatía protectora, imaginación fértil y acompañamiento amable en cierres de ciclo."},
]

RASHI_SANSKRIT: list[str] = [
    "Mesha (Aries)",
    "Vrishabha (Tauro)",
    "Mithuna (Géminis)",
    "Karka (Cáncer)",
    "Simha (Leo)",
    "Kanya (Virgo)",
    "Tula (Libra)",
    "Vrishchika (Escorpio)",
    "Dhanu (Sagitario)",
    "Makara (Capricornio)",
    "Kumbha (Acuario)",
    "Meena (Piscis)",
]

# BaZi: 10 Troncos Celestes (Tian Gan) y 12 Ramas Terrestres (Di Zhi)
HEAVENLY_STEMS: list[dict] = [
    {"pinyin": "Jia", "hanzi": "甲", "element": "Madera", "polarity": "Yang", "metaphor": "Árbol grande", "meaning": "Crecimiento recto, principios claros, protección y visión de largo plazo."},
    {"pinyin": "Yi", "hanzi": "乙", "element": "Madera", "polarity": "Yin", "metaphor": "Planta flexible", "meaning": "Adaptabilidad inteligente, diplomacia, resiliencia suave y sensibilidad estética."},
    {"pinyin": "Bing", "hanzi": "丙", "element": "Fuego", "polarity": "Yang", "metaphor": "Sol radiante", "meaning": "Calidez abierta, generosidad expresiva, entusiasmo que ilumina al grupo."},
    {"pinyin": "Ding", "hanzi": "丁", "element": "Fuego", "polarity": "Yin", "metaphor": "Llama de vela", "meaning": "Foco cálido, intuición fina, inspiración íntima y capacidad de guiar de cerca."},
    {"pinyin": "Wu", "hanzi": "戊", "element": "Tierra", "polarity": "Yang", "metaphor": "Montaña estable", "meaning": "Confiabilidad sólida, calma ante tormentas, lealtad y sentido práctico."},
    {"pinyin": "Ji", "hanzi": "己", "element": "Tierra", "polarity": "Yin", "metaphor": "Tierra fértil", "meaning": "Cuidado paciente, versatilidad cotidiana, nutrición discreta y talento organizador."},
    {"pinyin": "Geng", "hanzi": "庚", "element": "Metal", "polarity": "Yang", "metaphor": "Acero forjado", "meaning": "Determinación directa, sentido de justicia, lealtad franca y acción decisiva."},
    {"pinyin": "Xin", "hanzi": "辛", "element": "Metal", "polarity": "Yin", "metaphor": "Joya pulida", "meaning": "Precisión refinada, criterio estético, dignidad y claridad al discernir."},
    {"pinyin": "Ren", "hanzi": "壬", "element": "Agua", "polarity": "Yang", "metaphor": "Río caudaloso", "meaning": "Mente amplia, movilidad, ingenio adaptable y capacidad de conectar horizontes."},
    {"pinyin": "Gui", "hanzi": "癸", "element": "Agua", "polarity": "Yin", "metaphor": "Lluvia serena / Rocío", "meaning": "Empatía silenciosa, imaginación sutil, intuición perceptiva y calma reflexiva."},
]

EARTHLY_BRANCHES: list[dict] = [
    {"pinyin": "Zi", "hanzi": "子", "animal": "Rata", "element": "Agua", "hours": "23:00–01:00"},
    {"pinyin": "Chou", "hanzi": "丑", "animal": "Buey", "element": "Tierra", "hours": "01:00–03:00"},
    {"pinyin": "Yin", "hanzi": "寅", "animal": "Tigre", "element": "Madera", "hours": "03:00–05:00"},
    {"pinyin": "Mao", "hanzi": "卯", "animal": "Conejo", "element": "Madera", "hours": "05:00–07:00"},
    {"pinyin": "Chen", "hanzi": "辰", "animal": "Dragón", "element": "Tierra", "hours": "07:00–09:00"},
    {"pinyin": "Si", "hanzi": "巳", "animal": "Serpiente", "element": "Fuego", "hours": "09:00–11:00"},
    {"pinyin": "Wu", "hanzi": "午", "animal": "Caballo", "element": "Fuego", "hours": "11:00–13:00"},
    {"pinyin": "Wei", "hanzi": "未", "animal": "Cabra", "element": "Tierra", "hours": "13:00–15:00"},
    {"pinyin": "Shen", "hanzi": "申", "animal": "Mono", "element": "Metal", "hours": "15:00–17:00"},
    {"pinyin": "You", "hanzi": "酉", "animal": "Gallo", "element": "Metal", "hours": "17:00–19:00"},
    {"pinyin": "Xu", "hanzi": "戌", "animal": "Perro", "element": "Tierra", "hours": "19:00–21:00"},
    {"pinyin": "Hai", "hanzi": "亥", "animal": "Cerdo", "element": "Agua", "hours": "21:00–23:00"},
]

WUXING_DESC: dict[str, str] = {
    "Madera": "Crecimiento, flexibilidad, iniciativa y visión hacia adelante.",
    "Fuego": "Expresión, calidez, vitalidad social y entusiasmo.",
    "Tierra": "Estabilidad, centro, cuidado práctico y capacidad de sostener.",
    "Metal": "Claridad, estructura, discernimiento, límites y rigor.",
    "Agua": "Fluidez, sabiduría reflexiva, intuición y adaptación.",
}


def calculate_vedic_jyotish(
    date_str: str,
    time_str: str | None = "12:00",
    lat: float = 40.4168,
    lon: float = -3.7038,
    tz_name: str = "Europe/Madrid",
    time_unknown: bool = False,
) -> dict:
    """Calculate Sidereal (Lahiri Ayanamsa) Vedic Jyotish essentials + Lunar Nakshatra."""
    _, jd, _ = parse_local_to_utc(date_str, time_str, tz_name, time_unknown=time_unknown)
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    ayanamsa = swe.get_ayanamsa_ut(jd)
    sid_flags = SWE_FLAGS | swe.FLG_SIDEREAL

    sun_pos, _ = swe.calc_ut(jd, swe.SUN, sid_flags)
    moon_pos, _ = swe.calc_ut(jd, swe.MOON, sid_flags)
    sun_info = longitude_to_sign_info(sun_pos[0])
    moon_info = longitude_to_sign_info(moon_pos[0])

    # Lunar Nakshatra (27 divisions of 13°20' = 13.333333°)
    nak_size = 360.0 / 27.0
    nak_idx = int((moon_info["longitude"]) // nak_size) % 27
    pada = int(((moon_info["longitude"] % nak_size) // (nak_size / 4.0))) + 1
    nakshatra = {
        **NAKSHATRAS[nak_idx],
        "number": nak_idx + 1,
        "pada": pada,
    }

    lagna = None
    if not time_unknown:
        _, ascmc = swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)
        asc_sid = longitude_to_sign_info(ascmc[0])
        lagna = {
            **asc_sid,
            "rashi_sanskrit": RASHI_SANSKRIT[asc_sid["sign_index"]],
        }

    return {
        "school": "Astrología Védica (Jyotish)",
        "ayanamsa_name": "Lahiri / Chitrapaksha",
        "ayanamsa_deg": round(ayanamsa, 2),
        "why_different": (
            f"A diferencia del zodíaco tropical occidental, el Jyotish resta el desplazamiento de la "
            f"precesión de los equinoccios ({round(ayanamsa, 2)}° para tu fecha). Por eso muchos signos "
            f"se desplazan hacia el signo anterior y la Luna (Chandra Rashi) adquiere el protagonismo central."
        ),
        "sun_rashi": {
            **sun_info,
            "rashi_sanskrit": RASHI_SANSKRIT[sun_info["sign_index"]],
        },
        "moon_rashi": {
            **moon_info,
            "rashi_sanskrit": RASHI_SANSKRIT[moon_info["sign_index"]],
        },
        "lagna_ascendant": lagna,
        "nakshatra": nakshatra,
        "sources": resolve_sources(["SWISS", "BPHS"]),
    }


def _make_pillar(stem_idx: int, branch_idx: int, label: str, role: str) -> dict:
    stem = HEAVENLY_STEMS[stem_idx % 10]
    branch = EARTHLY_BRANCHES[branch_idx % 12]
    return {
        "label": label,
        "role": role,
        "stem": stem,
        "branch": branch,
        "chinese": f"{stem['hanzi']}{branch['hanzi']}",
        "title": f"{branch['animal']} de {stem['element']} {stem['polarity']}",
        "pinyin": f"{stem['pinyin']}-{branch['pinyin']}",
    }


def calculate_chinese_bazi(
    date_str: str,
    time_str: str | None = "12:00",
    tz_name: str = "Europe/Madrid",
    time_unknown: bool = False,
) -> dict:
    """Calculate Chinese Four Pillars (BaZi) using Swiss Ephemeris solar terms (Jieqi)."""
    utc_dt, jd, _ = parse_local_to_utc(date_str, time_str, tz_name, time_unknown=time_unknown)
    # Tropical solar longitude determines exact Jieqi solar year and solar month
    sun_pos, _ = swe.calc_ut(jd, swe.SUN, SWE_FLAGS)
    sun_lon = sun_pos[0] % 360.0

    local_year, local_month, local_day = [int(p) for p in date_str.strip().split("-")]
    local_hour = 12
    if not time_unknown and time_str:
        local_hour = int(time_str.strip().split(":")[0])

    # Solar year starts at Li Chun (Sun = 315°, ~Feb 4)
    bazi_year = local_year
    if local_month == 1 or (local_month == 2 and (sun_lon < 315.0 and sun_lon > 260.0)):
        bazi_year -= 1

    year_stem = (bazi_year - 4) % 10
    year_branch = (bazi_year - 4) % 12

    # Solar month index: 0 = Yin/Tiger (315°..345°), ..., 11 = Chou/Ox (285°..315°)
    solar_month_idx = int(((sun_lon - 315.0) % 360.0) // 30)
    month_branch = (solar_month_idx + 2) % 12
    month_stem = ((year_stem % 5) * 2 + 2 + solar_month_idx) % 10

    # Day pillar from local civil date's Julian Day Number (1900-01-01 = JD 2415021 = Jia-Xu idx 10)
    # In classical BaZi, 23:00–24:00 (Early Zi) starts the next day's branch cycle
    day_jd_noon = int(round(swe.julday(local_year, local_month, local_day, 12.0)))
    if not time_unknown and local_hour == 23:
        day_jd_noon += 1
    sexagenary_day = (10 + (day_jd_noon - 2415021)) % 60
    day_stem = sexagenary_day % 10
    day_branch = sexagenary_day % 12

    pillars = [
        _make_pillar(year_stem, year_branch, "Pilar del Año", "Raíces sociales, entorno generacional y primera impresión externa."),
        _make_pillar(month_stem, month_branch, "Pilar del Mes", "Clima vocacional, familia de origen y etapa productiva (regido por términos solares Jieqi)."),
        _make_pillar(day_stem, day_branch, "Pilar del Día (Maestro del Día)", "Tu núcleo personal en BaZi: el Tronco del Día define tu elemento esencial y la Rama tu plano íntimo."),
    ]

    hour_pillar = None
    if not time_unknown:
        hour_branch = ((local_hour + 1) // 2) % 12
        hour_stem = ((day_stem % 5) * 2 + hour_branch) % 10
        hour_pillar = _make_pillar(hour_stem, hour_branch, "Pilar de la Hora", "Aspiraciones personales, creatividad, legado y etapa madura.")
        pillars.append(hour_pillar)

    # Wu Xing (Five Elements count across visible stems & branches)
    wuxing = {"Madera": 0, "Fuego": 0, "Tierra": 0, "Metal": 0, "Agua": 0}
    for p in pillars:
        wuxing[p["stem"]["element"]] += 1
        wuxing[p["branch"]["element"]] += 1
    total_chars = len(pillars) * 2

    day_master = HEAVENLY_STEMS[day_stem]

    return {
        "school": "Astrología China (BaZi · Cuatro Pilares)",
        "solar_year_used": bazi_year,
        "sun_longitude": round(sun_lon, 2),
        "why_different": (
            "A diferencia del horóscopo popular chino (que solo mira el animal del año), el sistema clásico "
            "Ziping BaZi utiliza el calendario solar astronómico (términos solares Jieqi, empezando en 315° ~4 de febrero) "
            "y toma como centro tu Maestro del Día (Tronco Celeste del día de nacimiento)."
        ),
        "day_master": {
            **day_master,
            "summary": (
                f"Tu Maestro del Día es {day_master['element']} {day_master['polarity']} "
                f"({day_master['pinyin']} {day_master['hanzi']} — metáfora: '{day_master['metaphor']}'). "
                f"{day_master['meaning']}"
            ),
        },
        "pillars": pillars,
        "hour_omitted": time_unknown,
        "wuxing": {
            k: {
                "count": v,
                "pct": round(v / total_chars * 100),
                "description": WUXING_DESC[k],
            }
            for k, v in wuxing.items()
        },
        "sources": resolve_sources(["SWISS", "BAZI-ZIPING"]),
    }
