"""Catálogo bibliográfico y metodológico de fuentes astrológicas y astronómicas.

Cada interpretación en AstroLab Open referencia uno o más identificadores de este
catálogo para garantizar transparencia total: el usuario no especialista siempre sabe
qué parte es cálculo astronómico verificable y qué parte proviene de una tradición
interpretativa específica (helenística, tradicional, psicológica moderna, védica,
china o tarot simbólico).
"""

from __future__ import annotations

SOURCES: dict[str, dict] = {
    "SWISS": {
        "id": "SWISS",
        "short": "Swiss Ephemeris (Moshier / JPL)",
        "author": "Astrodienst AG (Dieter Koch & Alois Treindl)",
        "title": "Swiss Ephemeris — efemérides analíticas Moshier (FLG_MOSEPH) calibradas contra NASA JPL DE404/DE431",
        "year": "1997–presente",
        "tradition": "Astronomía computacional",
        "epistemology": "hecho_astronomico",
        "epistemology_label": "Cálculo astronómico verificable",
        "summary": (
            "Motor astronómico de código abierto ejecutado con las efemérides analíticas integradas de "
            "Steve Moshier (FLG_MOSEPH), calibradas contra las efemérides numéricas NASA JPL DE404/DE431 "
            "(precisión inferior a 0,1 segundos de arco en planetas y menor a 3 segundos de arco en la Luna "
            "sin depender de archivos binarios externos). Determina longitudes eclípticas, velocidades aparentes, "
            "retrogradaciones, fases lunares y cúspides de casas."
        ),
        "url": "https://www.astro.com/swisseph/",
    },
    "PTO-150": {
        "id": "PTO-150",
        "short": "Ptolomeo, Tetrabiblos (~150 d. C.)",
        "author": "Claudio Ptolomeo",
        "title": "Tetrabiblos (Apotelesmatika), Libros I–IV",
        "year": "c. 150 d. C.",
        "tradition": "Astrología helenística / clásica",
        "epistemology": "tradicion_clasica",
        "epistemology_label": "Tradición clásica occidental",
        "summary": (
            "Tratado fundacional de la astrología occidental. Sistematizó el zodíaco tropical "
            "(anclado en los equinoccios y solsticios), las regencias planetarias clásicas, las "
            "exaltaciones, los elementos, las cualidades estacionales y los cinco aspectos mayores (aspectos ptolemaicos)."
        ),
        "url": "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/home.html",
    },
    "VAL-175": {
        "id": "VAL-175",
        "short": "Vettius Valens, Antologías (~175 d. C.)",
        "author": "Vettius Valens de Antioquía",
        "title": "Anthologiae (Antologías), Libros I–IX",
        "year": "c. 150–175 d. C.",
        "tradition": "Astrología helenística",
        "epistemology": "tradicion_clasica",
        "epistemology_label": "Tradición helenística",
        "summary": (
            "Manual práctico más extenso conservado de la antigüedad grecorromana. Documenta el uso "
            "del sistema de Casas de Signos Enteros (Whole Sign), la doctrina de la secta (cartas diurnas "
            "y nocturnas) y los significados tradicionales de las doce casas."
        ),
        "url": "https://www.csus.edu/indiv/r/rileymt/Vettius%20Valens%20entire.pdf",
    },
    "LIL-1647": {
        "id": "LIL-1647",
        "short": "William Lilly, Christian Astrology (1647)",
        "author": "William Lilly",
        "title": "Christian Astrology",
        "year": "1647",
        "tradition": "Astrología tradicional renacentista",
        "epistemology": "tradicion_clasica",
        "epistemology_label": "Tradición renacentista europea",
        "summary": (
            "Obra de referencia de la astrología tradicional en lengua inglesa. Consolida las tablas "
            "de dignidades esenciales (domicilio, exaltación, detrimento, caída), significados concretos "
            "de planetas y casas, y la lectura práctica de aspectos aplicativos y separativos."
        ),
        "url": "https://www.skyscript.co.uk/texts.html",
    },
    "BREN-2017": {
        "id": "BREN-2017",
        "short": "Chris Brennan, Hellenistic Astrology (2017)",
        "author": "Chris Brennan",
        "title": "Hellenistic Astrology: The Study of Fate and Fortune",
        "year": "2017",
        "tradition": "Investigación histórica contemporánea",
        "epistemology": "investigacion_historica",
        "epistemology_label": "Síntesis histórico-académica",
        "summary": (
            "Estudio contemporáneo basado en traducciones críticas de textos griegos y latinos "
            "(Valens, Doroteo de Sidón, Pablo de Alejandría, Firmico Materno). Explica con claridad "
            "las diferencias entre casas de signos enteros y casas por cuadrantes como Placidus."
        ),
        "url": "https://www.hellenisticastrology.com/",
    },
    "RUD-1936": {
        "id": "RUD-1936",
        "short": "Dane Rudhyar, The Astrology of Personality (1936)",
        "author": "Dane Rudhyar",
        "title": "The Astrology of Personality",
        "year": "1936",
        "tradition": "Astrología humanista y psicológica",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Enfoque humanista / simbólico",
        "summary": (
            "Introduce la astrología centrada en la persona (no fatalista), inspirada en la psicología "
            "analítica de C. G. Jung. Propone leer la carta natal como un mapa simbólico de potencialidades "
            "y procesos de individuación, nunca como una sentencia rígida."
        ),
        "url": "https://www.khaldea.com/rudhyar/aop/",
    },
    "ARR-1975": {
        "id": "ARR-1975",
        "short": "Stephen Arroyo, Los Cuatro Elementos (1975)",
        "author": "Stephen Arroyo",
        "title": "Astrology, Psychology, and the Four Elements",
        "year": "1975",
        "tradition": "Astrología psicológica moderna",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Enfoque psicológico moderno",
        "summary": (
            "Referencia clara y accesible sobre el equilibrio de elementos (Fuego, Tierra, Aire, Agua) "
            "y modalidades (Cardinal, Fijo, Mutable) entendidos como patrones de energía, temperamento "
            "y estilo de procesamiento emocional."
        ),
        "url": "https://www.stephenarroyo.com/",
    },
    "HAN-1976": {
        "id": "HAN-1976",
        "short": "Robert Hand, Planets in Transit (1976)",
        "author": "Robert Hand",
        "title": "Planets in Transit: Life Cycles for Living",
        "year": "1976",
        "tradition": "Astrología moderna y tradicional",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Interpretación de tránsitos",
        "summary": (
            "Obra estándar sobre cómo interpretar los tránsitos planetarios actuales respecto a la carta "
            "natal. Distingue el ritmo de los planetas rápidos (clima breve) del peso estructural de "
            "planetas lentos como Saturno, Urano, Neptuno y Plutón."
        ),
        "url": "https://www.arhatmedia.com/",
    },
    "GRE-1976": {
        "id": "GRE-1976",
        "short": "Liz Greene, Saturno y Astrología Psicológica (1976)",
        "author": "Liz Greene",
        "title": "Saturn: A New Look at an Old Devil / The Astrological Neptune",
        "year": "1976–1996",
        "tradition": "Astrología psicológica junguiana",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Enfoque junguiano",
        "summary": (
            "Desarrolla una lectura matizada de los planetas transpersonales (Urano, Neptuno, Plutón) "
            "y de Saturno, despojándolos del miedo tradicional para abordarlos como retos de maduración "
            "y autoconocimiento."
        ),
        "url": "https://www.astro.com/astrowiki/en/Liz_Greene",
    },
    "BPHS": {
        "id": "BPHS",
        "short": "Brihat Parashara Hora Shastra (Jyotish clásico)",
        "author": "Tradición Parashara (compilación sánscrita clásica)",
        "title": "Brihat Parashara Hora Shastra (BPHS)",
        "year": "Tradición clásica india (s. VII–VIII aprox.)",
        "tradition": "Astrología védica (Jyotish)",
        "epistemology": "tradicion_vedica",
        "epistemology_label": "Tradición védica sidérea",
        "summary": (
            "Texto raíz del Jyotish. Utiliza el zodíaco sidéreo (corregido por la precesión de los "
            "equinoccios mediante el Ayanamsa Lahiri/Chitrapaksha, adoptado oficialmente por el Comité "
            "de Reforma del Calendario de la India en 1955) y otorga centralidad a la Luna y las 27 Nakshatras."
        ),
        "url": "https://en.wikipedia.org/wiki/Brihat_Parashara_Hora_Shastra",
    },
    "BAZI-ZIPING": {
        "id": "BAZI-ZIPING",
        "short": "Tradición Ziping BaZi (Cuatro Pilares)",
        "author": "Xu Ziping (s. X) y compilaciones clásicas (San Ming Tong Hui / Di Tian Sui)",
        "title": "Sistema Ziping BaZi — Cuatro Pilares del Destino y Wu Xing",
        "year": "Dinastía Song–Ming (s. X–XVII)",
        "tradition": "Metafísica china (BaZi / Wu Xing)",
        "epistemology": "tradicion_china",
        "epistemology_label": "Tradición china clásica",
        "summary": (
            "Sistema basado en el calendario solar sexagenario (10 Troncos Celestes × 12 Ramas Terrestres = "
            "60 combinaciones) y los Cinco Movimientos (Wu Xing: Madera, Fuego, Tierra, Metal, Agua). "
            "A diferencia del horóscopo popular por año, el núcleo del BaZi es el Maestro del Día (Tronco del Día) "
            "y el cambio de mes se rige por los 12 términos solares (Jieqi), no por el Año Nuevo Lunar."
        ),
        "url": "https://en.wikipedia.org/wiki/Four_Pillars_of_Destiny",
    },
    "WAI-1910": {
        "id": "WAI-1910",
        "short": "A. E. Waite, The Pictorial Key to the Tarot (1910)",
        "author": "Arthur Edward Waite (ilustraciones de Pamela Colman Smith)",
        "title": "The Pictorial Key to the Tarot",
        "year": "1910",
        "tradition": "Tarot Rider-Waite-Smith",
        "epistemology": "tradicion_simbolica",
        "epistemology_label": "Simbolismo iconográfico",
        "summary": (
            "Texto original que acompaña la baraja Rider-Waite-Smith, estándar moderno de referencia "
            "iconográfica. Se complementa aquí con la lectura reflexiva y no adivinatoría desarrollada por "
            "autoras contemporáneas como Rachel Pollack (Seventy-Eight Degrees of Wisdom, 1980)."
        ),
        "url": "https://www.sacred-texts.com/tarot/pkt/index.htm",
    },
    "EPIST-FORER": {
        "id": "EPIST-FORER",
        "short": "Forer (1949) & Carlson (1985, Nature) — Pensamiento Crítico",
        "author": "Bertram R. Forer (1949) / Shawn Carlson (1985)",
        "title": "The Fallacy of Personal Validation (1949) & A Double-Blind Test of Astrology (Nature, 1985)",
        "year": "1949 / 1985",
        "tradition": "Psicología cognitiva y metodología científica",
        "epistemology": "marco_cientifico",
        "epistemology_label": "Transparencia científica",
        "summary": (
            "Estudios clave sobre el efecto Barnum/Forer (tendencia humana a ver precisas descripciones "
            "genéricas) y la evaluación controlada de afirmaciones astrológicas. AstroLab Open incluye "
            "esta perspectiva para fomentar un uso honesto, reflexivo y crítico — incluyendo un grupo de "
            "control aleatorio en el diario de verificación."
        ),
        "url": "https://www.nature.com/articles/318419a0",
    },
}


def get_source(source_id: str) -> dict | None:
    """Return full bibliographic metadata for a source ID."""
    return SOURCES.get(source_id)


def list_sources() -> list[dict]:
    """Return all bibliographic sources ordered cleanly."""
    return list(SOURCES.values())


def resolve_sources(source_ids: list[str]) -> list[dict]:
    """Expand a list of source IDs into compact citation objects."""
    resolved = []
    for sid in source_ids:
        src = SOURCES.get(sid)
        if src:
            resolved.append(
                {
                    "id": src["id"],
                    "short": src["short"],
                    "tradition": src["tradition"],
                    "epistemology": src["epistemology"],
                    "epistemology_label": src["epistemology_label"],
                }
            )
    return resolved
