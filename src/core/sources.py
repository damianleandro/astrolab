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
    "DOR-075": {
        "id": "DOR-075",
        "short": "Doroteo de Sidón, Carmen Astrologicum (s. I d. C.)",
        "author": "Doroteo de Sidón",
        "title": "Carmen Astrologicum (Pentateuco astrológico)",
        "year": "c. 75 d. C.",
        "tradition": "Astrología helenística",
        "epistemology": "tradicion_clasica",
        "epistemology_label": "Tradición helenística",
        "summary": (
            "Poema didáctico en cinco libros que sentó las bases de la astrología helenística natal y "
            "electiva. Conservado a través de traducciones al persa medio y al árabe, sistematizó las "
            "triplicidades, los señores de secta, las dignidades planetarias y la lectura de ciclos de vida."
        ),
        "url": "https://en.wikipedia.org/wiki/Dorotheus_of_Sidon",
    },
    "BIR-1029": {
        "id": "BIR-1029",
        "short": "Al-Biruni, Kitab al-Tafhim (1029)",
        "author": "Abu Rayhan al-Biruni",
        "title": "Kitab al-Tafhim li-Awa'il Sina'at al-Tanjim (El libro de instrucción en los elementos del arte de la astrología)",
        "year": "1029",
        "tradition": "Astronomía y astrología islámica medieval",
        "epistemology": "tradicion_clasica",
        "epistemology_label": "Puente astronómico-clásico medieval",
        "summary": (
            "Manual enciclopédico escrito en formato de preguntas y respuestas por uno de los mayores "
            "científicos, matemáticos y astrónomos de la Edad de Oro islámica. Explica con extraordinaria "
            "claridad geometría esférica, astronomía posicional, dignidades esenciales y orbes planetarios, "
            "manteniendo siempre una postura sobria y crítica frente a la credulidad."
        ),
        "url": "https://en.wikipedia.org/wiki/Al-Biruni",
    },
    "KEP-1609": {
        "id": "KEP-1609",
        "short": "Johannes Kepler, Astronomia Nova (1609) & Tertius Interveniens (1610)",
        "author": "Johannes Kepler",
        "title": "Astronomia Nova (1609) & Tertius Interveniens (1610)",
        "year": "1609–1610",
        "tradition": "Astronomía moderna temprana y epistemología",
        "epistemology": "marco_cientifico",
        "epistemology_label": "Mecánica orbital y crítica al fatalismo",
        "summary": (
            "En Astronomia Nova Kepler formuló las leyes del movimiento planetario elíptico que explican "
            "geométricamente por qué los planetas parecen retrogradar desde la Tierra. En Tertius Interveniens "
            "defendió una postura intermedia y crítica: rechazó las predicciones fatalistas y supersticiosas, "
            "invitando a no confundir el cálculo celeste con determinismo sobre la voluntad humana."
        ),
        "url": "https://en.wikipedia.org/wiki/Astronomia_nova",
    },
    "GEO-2019": {
        "id": "GEO-2019",
        "short": "Demetra George, Ancient Astrology in Theory and Practice (2019–2022)",
        "author": "Demetra George",
        "title": "Ancient Astrology in Theory and Practice: A Manual of Traditional Techniques (Vol. I & II)",
        "year": "2019–2022",
        "tradition": "Investigación histórica y práctica tradicional",
        "epistemology": "investigacion_historica",
        "epistemology_label": "Síntesis histórico-académica",
        "summary": (
            "Tratado moderno de referencia que traduce y explica con rigor pedagógico las técnicas "
            "helenísticas y medievales: dignidades esenciales, planetas peregrinos, secta diurna/nocturna, "
            "condiciones de visibilidad solar y significados de las doce casas para lectores contemporáneos."
        ),
        "url": "https://www.demetra-george.com/",
    },
    "SAS-1985": {
        "id": "SAS-1985",
        "short": "Howard Sasportas, The Twelve Houses (1985)",
        "author": "Howard Sasportas",
        "title": "The Twelve Houses: An Introduction to the Houses in Astrological Interpretation",
        "year": "1985",
        "tradition": "Astrología psicológica moderna",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Enfoque psicológico moderno",
        "summary": (
            "Obra clásica de la astrología humanista y psicológica dedicada a las doce casas. Traduce cada "
            "casa en escenarios humanos reconocibles —infancia, vocación, vínculos, salud cotidiana y mundo "
            "interior— con calidez, ejemplos claros y sin fatalismo."
        ),
        "url": "https://www.astro.com/astrowiki/en/Howard_Sasportas",
    },
    "BRA-1992": {
        "id": "BRA-1992",
        "short": "Bernadette Brady, Predictive Astrology: The Eagle and the Lark (1992)",
        "author": "Bernadette Brady",
        "title": "Predictive Astrology: The Eagle and the Lark",
        "year": "1992",
        "tradition": "Astrología contemporánea de ciclos y tránsitos",
        "epistemology": "tradicion_psicologica",
        "epistemology_label": "Ciclos y tránsitos contemporáneos",
        "summary": (
            "Manual de referencia sobre ciclos planetarios, retornos (Saturno, Júpiter, nodos y solares), "
            "bucles de retrogradación en tránsito y cómo distinguir procesos estructurales de larga duración "
            "frente a activaciones pasajeras, siempre enfatizando el libre albedrío."
        ),
        "url": "https://www.bernadettebrady.com/",
    },
    "POL-1980": {
        "id": "POL-1980",
        "short": "Rachel Pollack, Seventy-Eight Degrees of Wisdom (1980)",
        "author": "Rachel Pollack",
        "title": "Seventy-Eight Degrees of Wisdom: A Tarot Journey to Self-Awareness",
        "year": "1980",
        "tradition": "Tarot simbólico y psicológico moderno",
        "epistemology": "tradicion_simbolica",
        "epistemology_label": "Tarot psicológico moderno",
        "summary": (
            "Considerada la obra fundacional del Tarot psicológico contemporáneo. Interpreta los 22 Arcanos "
            "Mayores de la baraja Rider-Waite-Smith como un viaje de maduración humana —con luces, sombras y "
            "dilemas cotidianos— desvinculándolo de la superstición adivinatoria."
        ),
        "url": "https://en.wikipedia.org/wiki/Rachel_Pollack",
    },
    "JOD-2004": {
        "id": "JOD-2004",
        "short": "Jodorowsky & Costa, La vía del Tarot (2004)",
        "author": "Alejandro Jodorowsky & Marianne Costa",
        "title": "La vía del Tarot (La Voie du Tarot)",
        "year": "2004",
        "tradition": "Tarot terapéutico y espejo simbólico",
        "epistemology": "tradicion_simbolica",
        "epistemology_label": "Tarot como espejo simbólico",
        "summary": (
            "Referencia indispensable en lengua española sobre el Tarot entendido como lenguaje visual "
            "para explorar el presente, dialogar con el inconsciente y estimular la creatividad personal, "
            "rechazando expresamente la idea de un futuro cerrado o inamovible."
        ),
        "url": "https://es.wikipedia.org/wiki/La_v%C3%ADa_del_Tarot",
    },
    "IAU-NASA": {
        "id": "IAU-NASA",
        "short": "IAU & NASA JPL — Definiciones Astronómicas Oficiales",
        "author": "Unión Astronómica Internacional (IAU) & NASA JPL Solar System Dynamics",
        "title": "IAU Astronomical Standards & NASA JPL Solar System Dynamics (Ephemeris & Orbital Mechanics)",
        "year": "Vigente (estándares IAU / JPL)",
        "tradition": "Astronomía observacional y mecánica celeste",
        "epistemology": "hecho_astronomico",
        "epistemology_label": "Definición astronómica oficial",
        "summary": (
            "Referencias científicas internacionales que definen el plano de la eclíptica, los equinoccios "
            "y solsticios, la precesión axial terrestre (~25.772 años), el movimiento retrógrado aparente por "
            "paralaje orbital, el ciclo sinódico lunar (~29,53 días) y los nodos de la órbita lunar."
        ),
        "url": "https://ssd.jpl.nasa.gov/",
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
