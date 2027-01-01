"""Contenido editorial de AstroLab Open en español claro, cálido y riguroso.

Este módulo ofrece guías introductorias, ensayos de temporada solar, notas de
lunaciones e ingresos planetarios, lecturas constructivas de sinastría por
elementos y los pilares editoriales permanentes del almanaque diario.

Principios editoriales:
1. Toda afirmación se apoya en el catálogo de 22 fuentes primarias y académicas
   registradas en `src.core.sources` y resuelve sus citas mediante `resolve_sources(...)`.
2. Se distingue siempre con transparencia entre el hecho astronómico verificable
   (efemérides JPL DE431 / Swiss Ephemeris y estándares IAU/NASA) y la lectura simbólica
   o psicológica de cada tradición.
3. Enfoque humanista, práctico y no fatalista: las cartas y ciclos invitan a la
   reflexión personal, nunca dictan sentencias sobre el destino.
"""

from __future__ import annotations

from src.core.sources import resolve_sources

# ---------------------------------------------------------------------------
# Helpers internos de tono por signo para lunaciones e ingresos
# ---------------------------------------------------------------------------

_SIGN_THEMES: dict[str, dict[str, str]] = {
    "Aries": {
        "focus": "la iniciativa, el coraje cotidiano y el impulso de abrir caminos propios",
        "new_moon_cue": "elegir un primer paso concreto sin esperar condiciones perfectas",
        "full_moon_cue": "notar dónde conviene actuar con decisión y dónde te ayuda hacer una pausa antes de responder",
        "ingress_lens": "un tono directo, emprendedor y enfocado en pasar de la idea a la acción",
    },
    "Tauro": {
        "focus": "la constancia, el cuidado del cuerpo, los recursos y el disfrute sin prisa",
        "new_moon_cue": "sembrar un hábito sencillo y sostenible que te dé calma real",
        "full_moon_cue": "revisar qué rutinas o acuerdos te nutren de verdad y cuáles sostienes solo por costumbre",
        "ingress_lens": "un ritmo pausado, práctico y atento al valor tangible de las cosas",
    },
    "Géminis": {
        "focus": "la curiosidad, el intercambio de ideas, la escritura y el diálogo cotidiano",
        "new_moon_cue": "abrir una conversación pendiente o aprender algo nuevo con mente despierta",
        "full_moon_cue": "ordenar el ruido informativo y distinguir las ideas que de verdad merecen tu atención",
        "ingress_lens": "agilidad mental, preguntas frescas y mayor facilidad para conectar perspectivas distintas",
    },
    "Cáncer": {
        "focus": "el hogar, la memoria afectiva, el autocuidado y los vínculos de confianza",
        "new_moon_cue": "cuidar tu espacio íntimo y preguntarte qué te hace sentir verdaderamente a salvo",
        "full_moon_cue": "reconocer tus necesidades emocionales con honestidad y cuidar límites sanos con quienes quieres",
        "ingress_lens": "mayor sensibilidad afectiva, búsqueda de refugio y atención a la vida cercana",
    },
    "Leo": {
        "focus": "la creatividad genuina, la calidez afectiva y el derecho a disfrutar lo que haces",
        "new_moon_cue": "dedicar tiempo a un proyecto o gesto expresivo que nazca del entusiasmo propio",
        "full_moon_cue": "celebrar tus logros sin depender del aplauso constante y compartir tu luz con generosidad",
        "ingress_lens": "expresividad cálida, orgullo creativo y ganas de poner el corazón en lo que importa",
    },
    "Virgo": {
        "focus": "el orden útil, el discernimiento, el oficio bien hecho y la salud cotidiana",
        "new_moon_cue": "ajustar un detalle práctico de tu semana que te ahorre desgaste innecesario",
        "full_moon_cue": "soltar la autoexigencia rígida y valorar el progreso real por encima de la perfección",
        "ingress_lens": "mirada analítica, sentido práctico y deseo de pulir procesos y hábitos diarios",
    },
    "Libra": {
        "focus": "el diálogo equilibrado, la estética, la justicia relacional y los acuerdos mutuos",
        "new_moon_cue": "proponer un acuerdo más justo en una relación importante sin postergar tu propia voz",
        "full_moon_cue": "observar dónde has cedido de más para evitar roces y cómo recuperar reciprocidad",
        "ingress_lens": "búsqueda de armonía, escucha diplomática y atención a la calidad de los vínculos",
    },
    "Escorpio": {
        "focus": "la honestidad profunda, la transformación emocional y la gestión consciente de los apegos",
        "new_moon_cue": "mirar de frente un tema que pide renovación sin dramatizar ni esconderlo",
        "full_moon_cue": "dejar ir una preocupación o resentimiento antiguo para recuperar energía vital",
        "ingress_lens": "intensidad serena, deseo de ir al fondo de los asuntos y menos tolerancia hacia lo superficial",
    },
    "Sagitario": {
        "focus": "el sentido de propósito, el aprendizaje amplio, los viajes y la perspectiva filosófica",
        "new_moon_cue": "ampliar tu horizonte con una lectura, un estudio o una meta que te inspire",
        "full_moon_cue": "contrastar tus grandes ideales con los pasos concretos que puedes dar hoy",
        "ingress_lens": "entusiasmo explorador, franqueza y ganas de mirar la vida con mayor perspectiva",
    },
    "Capricornio": {
        "focus": "la responsabilidad madura, la paciencia artesanal y las metas a largo plazo",
        "new_moon_cue": "definir una prioridad realista y comprometerte con un bloque de trabajo constante",
        "full_moon_cue": "reconocer el esfuerzo acumulado y soltar cargas que ya no te corresponden sostener",
        "ingress_lens": "sobriedad constructiva, enfoque estratégico y respeto por el tiempo que requieren las obras sólidas",
    },
    "Acuario": {
        "focus": "el pensamiento independiente, la amistad, los proyectos colectivos y la innovación",
        "new_moon_cue": "explorar una solución distinta a un problema habitual o acercarte a tu comunidad",
        "full_moon_cue": "equilibrar tu necesidad de libertad personal con la presencia cálida en tus vínculos",
        "ingress_lens": "claridad objetiva, espíritu inventivo y sensibilidad hacia el bien común",
    },
    "Piscis": {
        "focus": "la imaginación compasiva, el descanso reparador, el arte y la escucha intuitiva",
        "new_moon_cue": "reservar un espacio de silencio o creación libre para escuchar lo que necesitas cerrar",
        "full_moon_cue": "poner límites amables a tu empatía y distinguir la intuición serena de la confusión",
        "ingress_lens": "sensibilidad abierta, tono poético y mayor receptividad emocional y artística",
    },
}

_ELEMENT_NORMALIZE: dict[str, str] = {
    "fuego": "Fuego",
    "tierra": "Tierra",
    "aire": "Aire",
    "agua": "Agua",
}


def _normalize_sign(sign_name: str) -> str:
    """Match a Spanish sign name tolerating case and surrounding whitespace."""
    cleaned = sign_name.strip().lower()
    for canonical in _SIGN_THEMES:
        if canonical.lower() == cleaned:
            return canonical
    # Fallback sin tildes habituales
    accent_map = {
        "geminis": "Géminis",
        "cancer": "Cáncer",
    }
    return accent_map.get(cleaned, sign_name.strip() or "este signo")


def _normalize_element(element_name: str) -> str:
    """Normalize element names to Fuego, Tierra, Aire or Agua."""
    return _ELEMENT_NORMALIZE.get(element_name.strip().lower(), "Fuego")


def _with_sources(payload: dict, source_ids: list[str]) -> dict:
    """Attach both canonical source IDs and resolved citation metadata."""
    return {
        **payload,
        "sources": list(source_ids),
        "source_details": resolve_sources(source_ids),
    }


# ---------------------------------------------------------------------------
# 1. Guía en 3 pasos para personas que abren su carta natal por primera vez
# ---------------------------------------------------------------------------

BEGINNER_GUIDE_STEPS: list[dict] = [
    _with_sources(
        {
            "step": 1,
            "title": "Paso 1 · Astronomía frente a simbolismo y «Los Tres Grandes»",
            "summary": (
                "Tu carta natal parte de un hecho astronómico verificable: es una fotografía exacta de "
                "dónde se encontraban el Sol, la Luna y los planetas respecto a la Tierra en el instante "
                "y lugar en que naciste, calculada con efemérides de alta precisión derivadas de la NASA "
                "(Swiss Ephemeris). Sobre ese mapa real, distintas tradiciones culturales han construido "
                "un lenguaje simbólico para reflexionar sobre el temperamento y la vida cotidiana. "
                "Para empezar sin abrumarte, concéntrate en «Los Tres Grandes»: el Sol (tu pulso vital y "
                "lo que te da sentido consciente), la Luna (tu mundo emocional, tus hábitos de cuidado y "
                "cómo buscas seguridad) y el Ascendente (el signo que asomaba por el horizonte este al "
                "nacer, que simboliza tu manera natural de presentarte y encarar lo nuevo). Si no sabes "
                "tu hora exacta de nacimiento, el Sol y casi todos los planetas siguen siendo totalmente "
                "legibles; solo conviene dejar en pausa el Ascendente y las casas."
            ),
            "practical_tip": (
                "Lee primero tu Sol, tu Luna y tu Ascendente como si fueran tres personajes que conversan "
                "dentro de ti: uno decide qué te entusiasma, otro cuida cómo te sientes y el tercero abre "
                "la puerta al mundo."
            ),
        },
        ["SWISS", "IAU-NASA", "PTO-150", "RUD-1936", "ARR-1975"],
    ),
    _with_sources(
        {
            "step": 2,
            "title": "Paso 2 · Casas, aspectos y por qué cambian las escuelas Tropical, Védica y China",
            "summary": (
                "Una vez ubicados los planetas, las doce casas muestran en qué escenarios concretos de la "
                "vida diaria suelen expresarse esos temas (hogar, trabajo, amistades, proyectos), tal como "
                "desarrollan tanto la tradición antigua (Doroteo de Sidón, Vettius Valens, Demetra George) "
                "como la psicología contemporánea (Howard Sasportas). Existen distintas formas de trazarlas "
                "—como las Casas de Signos Enteros de la antigüedad helenística o sistemas por cuadrantes "
                "como Placidus— y ambas conviven hoy con rigor histórico. Los aspectos, por su parte, son "
                "ángulos geométricos entre planetas (conjunción, sextil, cuadratura, trígono y oposición) "
                "explicados desde Ptolomeo y Al-Biruni hasta la astrología psicológica moderna: en lugar de "
                "etiquetarlos como «buenos» o «malos», hoy se leen como diálogos fluidos o tensiones "
                "creativas que invitan a crecer. También verás que tu signo puede cambiar al comparar "
                "escuelas: la astrología occidental tropical ancla el zodíaco en los equinoccios y "
                "solsticios; la védica (Jyotish) usa el zodíaco sidéreo corregido por la precesión de las "
                "estrellas y prioriza la Luna y las 27 Nakshatras; y el BaZi chino se basa en el calendario "
                "solar sexagenario y los Cinco Movimientos (Wu Xing) alrededor del día de nacimiento. No se "
                "contradicen: son tres idiomas simbólicos distintos midiendo referencias astronómicas diferentes."
            ),
            "practical_tip": (
                "No intentes memorizar las doce casas ni todas las escuelas en un solo día. Elige primero "
                "un aspecto destacado de tu carta y compáralo con tu experiencia real; luego explora la "
                "mirada védica y la china por pura curiosidad cultural."
            ),
        },
        [
            "SWISS",
            "IAU-NASA",
            "PTO-150",
            "DOR-075",
            "VAL-175",
            "BIR-1029",
            "LIL-1647",
            "BREN-2017",
            "GEO-2019",
            "SAS-1985",
            "BPHS",
            "BAZI-ZIPING",
        ],
    ),
    _with_sources(
        {
            "step": 3,
            "title": "Paso 3 · Lectura reflexiva, tránsitos y pensamiento crítico ante el efecto Barnum",
            "summary": (
                "Los planetas siguen moviéndose cada día: cuando sus posiciones actuales forman ángulos "
                "con tu carta natal hablamos de tránsitos y retornos. La tradición interpretativa (Robert "
                "Hand, Bernadette Brady, Liz Greene) distingue el clima breve de los astros rápidos (Luna, "
                "Mercurio, Venus) de los procesos largos de maduración asociados a Júpiter, Saturno, Urano, "
                "Neptuno o Plutón, despojados hoy del antiguo tono fatalista —como ya defendía Johannes "
                "Kepler en su Tertius Interveniens (1610)—. Del mismo modo que el Tarot Rider-Waite-Smith "
                "(Waite, Rachel Pollack, Jodorowsky y Costa) se usa como espejo visual para ordenar "
                "preguntas y no como adivinación, una carta natal es más útil cuando fomenta autonomía. "
                "Mantén siempre activa tu brújula crítica: los estudios de Bertram Forer (1949) y Shawn "
                "Carlson (1985) demostraron lo fácil que es sentir como muy personal una frase vaga y "
                "halagadora (efecto Barnum/Forer). Cuestionar lo que lees, anotar qué encaja y qué no, y "
                "recordar que ninguna efeméride decide por ti es parte esencial de una lectura sana."
            ),
            "practical_tip": (
                "Usa las interpretaciones como preguntas para tu diario personal, nunca como excusas ni "
                "veredictos. Y para decisiones médicas, legales o financieras, apóyate siempre en evidencia "
                "y profesionales cualificados."
            ),
        },
        ["KEP-1609", "RUD-1936", "HAN-1976", "GRE-1976", "BRA-1992", "WAI-1910", "POL-1980", "JOD-2004", "EPIST-FORER"],
    ),
]


# ---------------------------------------------------------------------------
# 2. Ensayos de temporada solar para los 12 signos
# ---------------------------------------------------------------------------

SIGN_SEASON_ESSAYS: dict[str, dict] = {
    "Aries": _with_sources(
        {
            "season_title": "Temporada de Aries · El chispazo del equinoccio",
            "editorial_note": (
                "Astronómicamente, el ingreso del Sol en 0° de Aries marca el equinoccio de marzo —cuando "
                "el día y la noche se equilibran en todo el planeta, abriendo la primavera en el hemisferio "
                "norte y el otoño en el sur—. En el lenguaje simbólico tropical, esta temporada invita a "
                "recuperar la iniciativa, despejar indecisiones y dar el primer paso en aquello que lleva "
                "tiempo esperando. Es un mes ideal para probar ideas en pequeño y aprender en movimiento."
            ),
            "classical_vs_modern": (
                "En la tradición clásica de Ptolomeo y William Lilly, Aries es el domicilio diurno de "
                "Marte y lugar de exaltación del Sol: un signo de fuego cardinal asociado al vigor, la "
                "valentía directa y la prontitud para emprender. La astrología psicológica de Dane Rudhyar "
                "y Stephen Arroyo recoge ese impulso y lo lee hacia adentro como el proceso de afirmar "
                "la propia identidad, transformar la impaciencia en coraje consciente y actuar sin herir."
            ),
        },
        ["SWISS", "IAU-NASA", "PTO-150", "DOR-075", "VAL-175", "LIL-1647", "GEO-2019", "RUD-1936", "ARR-1975"],
    ),
    "Tauro": _with_sources(
        {
            "season_title": "Temporada de Tauro · Arraigo, ritmo y disfrute sensorial",
            "editorial_note": (
                "Tras el arranque del equinoccio, el recorrido solar por Tauro corresponde al tramo central "
                "de la estación, cuando el clima se asienta con mayor estabilidad. Simbólicamente, invita a "
                "bajar el ruido, cuidar el cuerpo y sostener con paciencia lo que merece crecer despacio. "
                "Es una temporada propicia para revisar finanzas cotidianas, disfrutar sabores sencillos y "
                "honrar el valor del trabajo constante."
            ),
            "classical_vs_modern": (
                "Ptolomeo y Lilly definieron a Tauro como tierra fija regida por Venus y exaltación de la "
                "Luna, vinculándolo con la fertilidad, la conservación de bienes y la firmeza de carácter. "
                "Desde el enfoque humanista de Rudhyar y Arroyo, esa solidez se entiende como búsqueda de "
                "seguridad interior, presencia corporal y discernimiento entre la estabilidad que nutre y "
                "la terquedad que impide adaptarse."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975"],
    ),
    "Géminis": _with_sources(
        {
            "season_title": "Temporada de Géminis · Curiosidad, puentes y conversación",
            "editorial_note": (
                "El paso del Sol por Géminis marca el cierre de la primavera boreal y del otoño austral, "
                "justo antes del cambio de solsticio. En lectura simbólica, abre un mes ligero y curioso "
                "en el que cobran protagonismo el aprendizaje, la lectura, los mensajes y el intercambio "
                "cercano. Resulta un buen momento para formular mejores preguntas y explorar dos puntos de "
                "vista antes de sacar conclusiones apresuradas."
            ),
            "classical_vs_modern": (
                "Para la astrología clásica (Ptolomeo, Valens y Lilly), Géminis es un signo bicorpóreo de "
                "aire regido por Mercurio, ligado al ingenio, el comercio, la elocuencia y la destreza "
                "intelectual. La tradición psicológica de Rudhyar y Arroyo lo interpreta como la mente que "
                "conecta fragmentos dispersos, recordando que su principal desafío no es la falta de ideas "
                "sino cultivar atención sostenida en medio de tantos estímulos."
            ),
        },
        ["SWISS", "PTO-150", "VAL-175", "LIL-1647", "RUD-1936", "ARR-1975"],
    ),
    "Cáncer": _with_sources(
        {
            "season_title": "Temporada de Cáncer · Solsticio, refugio y memoria viva",
            "editorial_note": (
                "El ingreso del Sol en 0° de Cáncer coincide con el solsticio de junio —el día más largo "
                "del año en el hemisferio norte y la noche más larga en el sur—, un punto de inflexión "
                "astronómico muy visible en la luz diaria. Simbólicamente, dirige la mirada hacia el hogar, "
                "las raíces afectivas y el cuidado mutuo. Es una invitación cálida a proteger tu energía y "
                "atender qué relaciones te ofrecen verdadera pertenencia."
            ),
            "classical_vs_modern": (
                "En los textos de Ptolomeo y Lilly, Cáncer es agua cardinal, domicilio único de la Luna y "
                "exaltación de Júpiter, asociado históricamente a la protección, la familia y la fecundidad. "
                "Rudhyar y Arroyo profundizaron esta imagen en clave emocional: Cáncer simboliza la "
                "necesidad humana de apego seguro y el aprendizaje de cuidar sin sobreproteger ni encerrarse "
                "en viejas heridas."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975"],
    ),
    "Leo": _with_sources(
        {
            "season_title": "Temporada de Leo · Calidez creativa y presencia genuina",
            "editorial_note": (
                "Durante el tránsito solar por Leo nos encontramos en el corazón de la estación iniciada en "
                "el solsticio de junio, un tramo de intensidad estable y bien definida. En clave simbólica, "
                "anima a recuperar el juego, la expresión personal y la generosidad del corazón. Es un buen "
                "recordatorio de que disfrutar lo que creas también forma parte de una vida equilibrada."
            ),
            "classical_vs_modern": (
                "La tradición clásica de Ptolomeo y Lilly asigna a Leo el domicilio del Sol y la cualidad "
                "de fuego fijo, destacando la nobleza de ánimo, la lealtad y la visibilidad pública. La "
                "astrología psicológica de Rudhyar y Arroyo traslada ese foco del estatus exterior a la "
                "autenticidad interior: aprender a valorarse desde adentro para compartir calidez sin "
                "depender de la aprobación ajena."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975"],
    ),
    "Virgo": _with_sources(
        {
            "season_title": "Temporada de Virgo · Discernimiento, oficio y cuidado práctico",
            "editorial_note": (
                "El Sol en Virgo recorre las semanas previas al equinoccio de septiembre, una etapa de "
                "transición que tradicionalmente evoca preparación, cosecha y ajuste de rutinas. En el plano "
                "reflexivo, favorece ordenar pendientes, simplificar lo complejo y prestar atención a los "
                "hábitos de descanso y alimentación. Su regalo cotidiano es el cuidado útil sin caer en la "
                "obsesión por el error."
            ),
            "classical_vs_modern": (
                "Ptolomeo y Lilly reconocieron en Virgo un signo de tierra mutable en el que Mercurio "
                "ostenta a la vez domicilio y exaltación, destacando la precisión artesanal, el análisis y "
                "el servicio práctico. Autores modernos como Arroyo y Liz Greene añaden una valiosa lectura "
                "psicológica: cuando la necesidad de orden se vuelve demasiado estricta puede convertirse en "
                "autocrítica; integrada con amabilidad, se vuelve lucidez y maestría cotidiana."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
    "Libra": _with_sources(
        {
            "season_title": "Temporada de Libra · El equinoccio y el arte del encuentro",
            "editorial_note": (
                "El paso del Sol por 0° de Libra señala astronómicamente el equinoccio de septiembre —otoño "
                "en el hemisferio norte, primavera en el sur—, cuando la luz diurna vuelve a repartirse por "
                "igual. La imagen clásica de la balanza invita a revisar cómo equilibramos el dar y el "
                "recibir en nuestras relaciones, proyectos y conversaciones. Es una temporada favorable para "
                "buscar belleza, escuchar con calma y renegociar acuerdos."
            ),
            "classical_vs_modern": (
                "En la astrología clásica (Ptolomeo, Valens y Lilly), Libra es aire cardinal, domicilio "
                "diurno de Venus y exaltación de Saturno: combina aprecio estético con sentido de justicia "
                "y medida. La mirada psicológica de Rudhyar, Arroyo y Greene subraya que la verdadera armonía "
                "no consiste en evitar cualquier desacuerdo, sino en dialogar con honestidad respetando "
                "tanto al otro como la propia postura."
            ),
        },
        ["SWISS", "PTO-150", "VAL-175", "LIL-1647", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
    "Escorpio": _with_sources(
        {
            "season_title": "Temporada de Escorpio · Hondura emocional y renovación",
            "editorial_note": (
                "El recorrido solar por Escorpio ocupa el tramo central de la estación iniciada en "
                "septiembre, un periodo de contraste marcado en los ciclos de la naturaleza. Simbólicamente, "
                "propone mirar bajo la superficie con serenidad, reconocer qué etapas han cumplido su ciclo "
                "y cultivar una honestidad emocional que libere en vez de pesar. Es un tiempo fértil para "
                "la introspección, la terapia o la reorganización de compromisos profundos."
            ),
            "classical_vs_modern": (
                "En la tradición clásica de Ptolomeo y Lilly, Escorpio es agua fija y domicilio nocturno de "
                "Marte, asociado a la reserva estratégica, la tenacidad y la capacidad de atravesar crisis "
                "con temple. La astrología moderna incorpora a Plutón como corregente y, desde Rudhyar y "
                "Liz Greene, deja atrás el tono temible para leer este signo como un laboratorio de "
                "transformación psicológica, duelo sano y regeneración."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "BREN-2017", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
    "Sagitario": _with_sources(
        {
            "season_title": "Temporada de Sagitario · Horizonte abierto y sentido vital",
            "editorial_note": (
                "Mientras el Sol atraviesa Sagitario nos acercamos al solsticio de diciembre, cerrando una "
                "etapa del año solar con ganas de levantar la vista. En el plano simbólico, esta temporada "
                "despierta el apetito por aprender, viajar, conversar sobre ideas amplias y recuperar el "
                "sentido del humor. Invita a preguntarse no solo qué hacemos cada día, sino para qué lo "
                "hacemos."
            ),
            "classical_vs_modern": (
                "Ptolomeo y Lilly asignaron a Sagitario el fuego mutable y el domicilio diurno de Júpiter, "
                "vinculándolo con la amplitud de miras, la filosofía, las leyes y el entusiasmo generoso. "
                "Rudhyar y Arroyo lo leen hoy como el impulso humano de construir significado y abrirse a "
                "otras culturas, señalando con cariño el equilibrio entre soñar en grande y cumplir lo "
                "prometido en lo pequeño."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975"],
    ),
    "Capricornio": _with_sources(
        {
            "season_title": "Temporada de Capricornio · Solsticio, estructura y madurez",
            "editorial_note": (
                "El ingreso del Sol en 0° de Capricornio coincide con el solsticio de diciembre —inicio del "
                "invierno en el hemisferio norte y del verano en el sur—, marcando el punto en que la "
                "inclinación solar invierte su marcha. Simbólicamente, invita a ordenar prioridades con "
                "realismo, valorar el esfuerzo paciente y construir cimientos duraderos para el ciclo que "
                "comienza. Es una temporada de sobriedad fecunda y objetivos bien medidos."
            ),
            "classical_vs_modern": (
                "En los tratados de Ptolomeo y Lilly, Capricornio es tierra cardinal, domicilio de Saturno "
                "y exaltación de Marte, emblema de disciplina, previsión y liderazgo sostenido. Liz Greene "
                "y Dane Rudhyar renovaron profundamente esta visión: lejos de asociar a Saturno con "
                "castigo o rigidez, lo interpretan como el arte de madurar con integridad, asumir límites "
                "saludables y construir una autoridad interior serena."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
    "Acuario": _with_sources(
        {
            "season_title": "Temporada de Acuario · Mirada libre y pulso colectivo",
            "editorial_note": (
                "El paso del Sol por Acuario se sitúa en el corazón de la estación iniciada en diciembre, "
                "cuando el ritmo del nuevo año ya está en marcha. En el lenguaje simbólico, anima a pensar "
                "con criterio propio, renovar hábitos estancados y cuidar los proyectos compartidos con "
                "amistades o comunidades. Es un buen mes para experimentar ideas frescas sin perder el "
                "contacto humano."
            ),
            "classical_vs_modern": (
                "La astrología clásica de Ptolomeo, Valens y Lilly consideró a Acuario aire fijo y domicilio "
                "diurno de Saturno, destacando la claridad sistemática, el rigor intelectual y el compromiso "
                "con estructuras sociales amplias. La astrología moderna suma a Urano como corregente y, con "
                "Rudhyar, Arroyo y Greene, lo interpreta como originalidad, conciencia cívica y el reto de "
                "unir independencia mental con empatía cercana."
            ),
        },
        ["SWISS", "PTO-150", "VAL-175", "LIL-1647", "BREN-2017", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
    "Piscis": _with_sources(
        {
            "season_title": "Temporada de Piscis · Cierre de ciclo, arte y compasión",
            "editorial_note": (
                "Con el Sol en Piscis concluye el recorrido anual del zodíaco tropical antes de volver al "
                "equinoccio de marzo. Simbólicamente, ofrece una pausa sensible para asimilar lo vivido, "
                "descansar, crear sin rigidez y cerrar capítulos con gratitud. Es una temporada ideal para "
                "escuchar la música interna de tus emociones manteniendo a la vez pequeños anclajes "
                "prácticos en el día a día."
            ),
            "classical_vs_modern": (
                "Para Ptolomeo y Lilly, Piscis es agua mutable, domicilio nocturno de Júpiter y exaltación "
                "de Venus, asociado a la benevolencia, la imaginación y la hospitalidad. La escuela moderna "
                "añade a Neptuno como corregente; desde Rudhyar, Arroyo y Liz Greene se lee como un espacio "
                "de sensibilidad artística y empatía profunda, donde el aprendizaje clave consiste en "
                "honrar la intuición sin diluir los propios límites."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "RUD-1936", "ARR-1975", "GRE-1976"],
    ),
}


# ---------------------------------------------------------------------------
# 3. Guías de lunaciones (Luna Nueva y Luna Llena)
# ---------------------------------------------------------------------------

LUNATION_GUIDES: dict[str, dict] = {
    "Luna Nueva": _with_sources(
        {
            "title": "Luna Nueva · Conjunción solar-lunar y comienzo silencioso",
            "astronomy": (
                "Ocurre cuando la Luna se sitúa aproximadamente en la misma longitud eclíptica que el Sol "
                "(elongación cercana a 0°). Su cara iluminada mira hacia el Sol y no hacia la Tierra, por lo "
                "que el cielo nocturno se vuelve más oscuro y la Luna resulta prácticamente invisible a "
                "simple vista."
            ),
            "symbolism": (
                "Tanto en la tradición clásica de Ptolomeo y Valens como en la astrología humanista de "
                "Rudhyar y el estudio de ciclos de Robert Hand, la Luna Nueva marca la apertura de un ciclo "
                "sinódico de unos 29,5 días. Simbólicamente funciona como una página en blanco: un momento "
                "sosegado para definir intenciones realistas, iniciar hábitos pequeños o replantear un rumbo "
                "sin prisa por ver resultados inmediatos."
            ),
            "reflection_prompt": (
                "¿Qué propósito sencillo y concreto merece tu energía durante las próximas cuatro semanas?"
            ),
        },
        ["SWISS", "IAU-NASA", "PTO-150", "DOR-075", "VAL-175", "RUD-1936", "HAN-1976", "BRA-1992"],
    ),
    "Luna Llena": _with_sources(
        {
            "title": "Luna Llena · Oposición solar-lunar y claridad de balance",
            "astronomy": (
                "Se produce cuando la Tierra queda entre el Sol y la Luna (elongación de 180° en longitud "
                "eclíptica). Al recibir la luz solar de frente desde nuestra perspectiva, el disco lunar se "
                "muestra completamente iluminado durante toda la noche."
            ),
            "symbolism": (
                "En lectura simbólica (Rudhyar, Hand y la tradición clásica de Ptolomeo), la Luna Llena "
                "representa el punto de máxima visibilidad del ciclo mensual. Suele vivirse como un tiempo "
                "de balance, cierre parcial o toma de conciencia emocional: aquello que empezó a gestarse "
                "dos semanas atrás se ve ahora con mayor nitidez, ayudándote a celebrar avances y soltar "
                "tensiones innecesarias."
            ),
            "reflection_prompt": (
                "¿Qué situación ves hoy con más claridad y qué hábito o preocupación puedes dejar ir con calma?"
            ),
        },
        ["SWISS", "IAU-NASA", "PTO-150", "VAL-175", "RUD-1936", "HAN-1976", "BRA-1992"],
    ),
}


def build_lunation_note(lunation_type: str, sign_name: str) -> str:
    """Genera una nota editorial clara y no determinista para una lunación en un signo."""
    normalized_sign = _normalize_sign(sign_name)
    theme = _SIGN_THEMES.get(normalized_sign)
    cleaned_type = lunation_type.strip().lower()

    if "nueva" in cleaned_type:
        if theme:
            return (
                f"Astronómicamente, el Sol y la Luna se alinean en el mismo grado de {normalized_sign} "
                f"(elongación 0°), abriendo un nuevo ciclo lunar de ~29,5 días. En lectura simbólica, "
                f"este comienzo pone el foco en {theme['focus']}: es un buen momento para "
                f"{theme['new_moon_cue']}."
            )
        return (
            f"Astronómicamente, el Sol y la Luna se alinean en {normalized_sign} (elongación 0°), "
            "iniciando un nuevo ciclo lunar de ~29,5 días. En clave reflexiva, invita a formular una "
            "intención sencilla y realista para las próximas semanas."
        )

    if "llena" in cleaned_type:
        if theme:
            return (
                f"Astronómicamente, la Luna alcanza el punto opuesto al Sol (180°) desde el signo de "
                f"{normalized_sign}, mostrando su disco totalmente iluminado. Simbólicamente, trae "
                f"claridad y balance en torno a {theme['focus']}: aprovecha estos días para "
                f"{theme['full_moon_cue']}."
            )
        return (
            f"Astronómicamente, la Luna se opone al Sol (180°) desde {normalized_sign}, iluminando por "
            "completo su disco visible. En clave reflexiva, invita a hacer balance con serenidad y "
            "soltar lo que ya cumplió su función."
        )

    # Fallback respetuoso para cualquier otra fase (p. ej. Cuarto Creciente o Menguante)
    focus_clause = f" en torno a {theme['focus']}" if theme else ""
    return (
        f"La fase «{lunation_type}» con la Luna en {normalized_sign} señala un punto intermedio "
        f"del ciclo astronómico mensual. En clave simbólica, ofrece una pausa útil para observar "
        f"cómo evolucionan tus prioridades cotidianas{focus_clause}."
    )


# ---------------------------------------------------------------------------
# 4. Guías de ingresos planetarios (cambios de signo en el cielo)
# ---------------------------------------------------------------------------

INGRESS_GUIDES: dict[str, dict] = {
    "Sol": _with_sources(
        {
            "planet": "Sol",
            "tempo": "~30 días por signo",
            "astronomy_note": (
                "El movimiento aparente del Sol recorre los 360° de la eclíptica a lo largo del año "
                "trópico, cambiando de signo aproximadamente una vez al mes."
            ),
            "symbolic_shift": (
                "Inaugura una nueva temporada solar y cambia el telón de fondo del mes: orienta la "
                "atención colectiva hacia nuevas prioridades vitales y preguntas de propósito."
            ),
            "daily_guidance": (
                "Ajusta tus metas del mes al ritmo de la temporada sin exigirte mantener siempre la misma "
                "velocidad todo el año."
            ),
        },
        ["SWISS", "PTO-150", "RUD-1936", "HAN-1976"],
    ),
    "Mercurio": _with_sources(
        {
            "planet": "Mercurio",
            "tempo": "~15 a 60 días por signo (según retrogradaciones)",
            "astronomy_note": (
                "Al ser el planeta más cercano al Sol, su velocidad aparente cambia con rapidez y puede "
                "permanecer más semanas en un signo cuando ocurre su retrogradación aparente."
            ),
            "symbolic_shift": (
                "Modifica el estilo de las conversaciones, el foco mental, la forma de organizar tareas "
                "y el modo en que procesamos información cotidiana."
            ),
            "daily_guidance": (
                "Observa si te conviene hablar con más franqueza, escuchar con calma o poner tus ideas "
                "por escrito antes de decidir."
            ),
        },
        ["SWISS", "IAU-NASA", "KEP-1609", "PTO-150", "BIR-1029", "LIL-1647", "HAN-1976", "BRA-1992"],
    ),
    "Venus": _with_sources(
        {
            "planet": "Venus",
            "tempo": "~24 a 30 días por signo (hasta ~4 meses si retrograda)",
            "astronomy_note": (
                "Su órbita interior la mantiene siempre relativamente cerca del Sol en el cielo, cambiando "
                "de signo casi cada mes salvo en sus ciclos retrógrados."
            ),
            "symbolic_shift": (
                "Colorea el clima afectivo, el disfrute estético, la armonía en los vínculos y la forma "
                "en que valoramos nuestro tiempo y nuestros recursos."
            ),
            "daily_guidance": (
                "Presta atención a pequeños gestos de cuidado, belleza y reciprocidad que mejoran el ánimo "
                "diario."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "HAN-1976"],
    ),
    "Marte": _with_sources(
        {
            "planet": "Marte",
            "tempo": "~6 a 7 semanas por signo (hasta ~6 meses con retrogradación)",
            "astronomy_note": (
                "Como primer planeta exterior a la órbita terrestre, su ciclo sinódico de unos 26 meses "
                "alterna tránsitos ágiles con estancias prolongadas."
            ),
            "symbolic_shift": (
                "Cambia la manera en que canalizamos la energía física, el empuje laboral, la iniciativa "
                "y la gestión saludable de los desacuerdos."
            ),
            "daily_guidance": (
                "Dirige tu impulso hacia tareas concretas que requieran determinación y evita desgastarte "
                "en discusiones estériles."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "HAN-1976"],
    ),
    "Júpiter": _with_sources(
        {
            "planet": "Júpiter",
            "tempo": "~1 año por signo",
            "astronomy_note": (
                "Tarda cerca de 11,86 años en completar una vuelta alrededor del Sol, por lo que su cambio "
                "de signo es un hito anual bien definido en las efemérides."
            ),
            "symbolic_shift": (
                "Señala el área de expansión cultural, aprendizaje, confianza y oportunidades de "
                "crecimiento que cobra relieve durante todo un año."
            ),
            "daily_guidance": (
                "Cultiva la curiosidad y el optimismo con criterio práctico: crecer bien también implica "
                "elegir con medida."
            ),
        },
        ["SWISS", "PTO-150", "LIL-1647", "HAN-1976", "RUD-1936"],
    ),
    "Saturno": _with_sources(
        {
            "planet": "Saturno",
            "tempo": "~2,5 años por signo",
            "astronomy_note": (
                "Con un periodo orbital de unos 29,5 años, cada ingreso de Saturno abre un ciclo "
                "prolongado que suele incluir varios pasos por el grado inicial debido a sus retrogradaciones."
            ),
            "symbolic_shift": (
                "En lugar de leerse con temor, la astrología psicológica y de tránsitos (Greene, Hand) "
                "interpreta su cambio de signo como un nuevo ciclo de maduración, responsabilidad, oficio "
                "y construcción de bases duraderas."
            ),
            "daily_guidance": (
                "Pregúntate qué estructura merece tu constancia durante los próximos años y qué límites "
                "sanos te darán mayor paz."
            ),
        },
        ["SWISS", "IAU-NASA", "PTO-150", "LIL-1647", "HAN-1976", "GRE-1976", "BRA-1992"],
    ),
    "Urano": _with_sources(
        {
            "planet": "Urano",
            "tempo": "~7 años por signo",
            "astronomy_note": (
                "Descubierto con telescopio en 1781, completa una órbita solar cada ~84 años, por lo que "
                "su entrada en un nuevo signo ocurre apenas una vez por década."
            ),
            "symbolic_shift": (
                "En la tradición moderna (Rudhyar, Hand, Greene), simboliza periodos generacionales de "
                "innovación, cambios culturales, replanteamiento tecnológico y búsqueda de mayor libertad "
                "creativa."
            ),
            "daily_guidance": (
                "Mantén flexibilidad mental frente a lo nuevo: renovar hábitos con curiosidad reduce la "
                "resistencia al cambio."
            ),
        },
        ["SWISS", "RUD-1936", "HAN-1976", "GRE-1976"],
    ),
    "Neptuno": _with_sources(
        {
            "planet": "Neptuno",
            "tempo": "~14 años por signo",
            "astronomy_note": (
                "Observado en 1846 gracias al cálculo matemático previo, tarda ~165 años en recorrer el "
                "zodíaco completo; sus cambios de signo marcan épocas culturales enteras."
            ),
            "symbolic_shift": (
                "En lectura simbólica moderna (Greene, Hand), refleja el clima de la imaginación "
                "colectiva, las corrientes artísticas, los ideales compasivos y la sensibilidad espiritual "
                "de una generación."
            ),
            "daily_guidance": (
                "Alimenta tu sensibilidad creativa sin descuidar los datos concretos y el descanso diario."
            ),
        },
        ["SWISS", "RUD-1936", "HAN-1976", "GRE-1976"],
    ),
    "Plutón": _with_sources(
        {
            "planet": "Plutón",
            "tempo": "~12 a 30 años por signo (órbita muy elíptica)",
            "astronomy_note": (
                "Planeta enano descubierto en 1930 cuya órbita excéntrica de ~248 años hace que permanezca "
                "mucho más tiempo en unos signos que en otros."
            ),
            "symbolic_shift": (
                "La astrología psicológica contemporánea (Greene, Hand, Rudhyar) lee sus rarísimos ingresos "
                "como grandes ciclos históricos de transformación profunda, renovación institucional y "
                "conciencia psicológica, siempre lejos de predicciones catastrofistas."
            ),
            "daily_guidance": (
                "Enfócate en los cambios honestos y sostenibles que sí están en tus manos en tu vida "
                "cotidiana."
            ),
        },
        ["SWISS", "RUD-1936", "HAN-1976", "GRE-1976"],
    ),
}


def build_ingress_note(planet_name: str, to_sign: str) -> str:
    """Genera una nota editorial clara cuando un planeta cambia de signo en el cielo."""
    normalized_sign = _normalize_sign(to_sign)
    guide = INGRESS_GUIDES.get(planet_name.strip())
    theme = _SIGN_THEMES.get(normalized_sign)

    if guide and theme:
        return (
            f"{guide['planet']} ingresa en {normalized_sign} (cadencia astronómica: {guide['tempo']}). "
            f"Simbólicamente, este cambio aporta {theme['ingress_lens']} en los temas ligados a "
            f"{guide['planet']}: {guide['symbolic_shift'][0].lower()}{guide['symbolic_shift'][1:]} "
            f"Sugerencia práctica: {guide['daily_guidance']}"
        )

    if guide:
        return (
            f"{guide['planet']} ingresa en {normalized_sign} (cadencia astronómica: {guide['tempo']}). "
            f"{guide['symbolic_shift']} {guide['daily_guidance']}"
        )

    lens = f" con {theme['ingress_lens']}" if theme else ""
    return (
        f"El paso astronómico de {planet_name} hacia {normalized_sign} renueva el matiz simbólico del "
        f"cielo{lens}. Tómalo como una invitación a observar qué hábitos o conversaciones cobran "
        "frescura en este periodo."
    )


# ---------------------------------------------------------------------------
# 5. Sinastría por elementos: lecturas respetuosas, no fatalistas y útiles
# ---------------------------------------------------------------------------

_SYNASTRY_SOURCES = ["ARR-1975", "PTO-150", "RUD-1936", "EPIST-FORER"]

SYNASTRY_ELEMENT_PAIRINGS: dict[tuple[str, str], dict] = {
    ("Fuego", "Fuego"): _with_sources(
        {
            "elements": ["Fuego", "Fuego"],
            "title": "Doble chispa · Entusiasmo compartido y ritmo vivo",
            "natural_flow": (
                "Según la lectura elemental de Arroyo y la afinidad clásica de Ptolomeo, dos temperamentos "
                "de Fuego se reconocen de inmediato en la franqueza, la espontaneidad y las ganas de "
                "emprender proyectos juntos. Rara vez falta vitalidad ni motivación mutua."
            ),
            "growth_edge": (
                "Cuando ambos quieren llevar la iniciativa al mismo tiempo o responden en caliente, los "
                "roces pueden subir rápido de volumen —aunque suelen apagarse igual de pronto si hay "
                "humor y escucha."
            ),
            "care_tip": (
                "Turnarse el liderazgo según el proyecto y pactar pequeñas pausas para enfriar el ánimo "
                "antes de discutir decisiones importantes."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Tierra", "Tierra"): _with_sources(
        {
            "elements": ["Tierra", "Tierra"],
            "title": "Cimiento compartido · Constancia, lealtad y sentido práctico",
            "natural_flow": (
                "Dos perfiles con fuerte Tierra comparten respeto por los hechos, la palabra cumplida y el "
                "cuidado de lo cotidiano. Suelen construir acuerdos claros, hogares cómodos y proyectos "
                "que maduran con serenidad."
            ),
            "growth_edge": (
                "La comodidad de lo conocido puede volverse rutina excesiva o resistencia a conversar "
                "cambios emocionales cuando cada uno se aferra a su propio método."
            ),
            "care_tip": (
                "Reservar espacio deliberado para la novedad, el juego y expresar en voz alta el afecto "
                "más allá de los gestos prácticos."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Aire", "Aire"): _with_sources(
        {
            "elements": ["Aire", "Aire"],
            "title": "Diálogo en sintonía · Curiosidad, ideas y frescura mental",
            "natural_flow": (
                "El encuentro entre dos personas de Aire brilla en la conversación, el humor inteligente "
                "y el respeto por la independencia mutua. Suelen ser grandes cómplices intelectuales y "
                "amigos capaces de hablar de todo sin ahogarse."
            ),
            "growth_edge": (
                "Hablar con brillantez sobre lo que sienten no siempre equivale a sentirlo en el cuerpo: "
                "a veces cuesta aterrizar los planes o sostener conversaciones vulnerables sin analizarlas "
                "en exceso."
            ),
            "care_tip": (
                "Bajar algunas ideas a compromisos sencillos en el calendario y preguntar también «¿cómo "
                "lo sientes hoy?» además de «¿qué opinas?»."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Agua", "Agua"): _with_sources(
        {
            "elements": ["Agua", "Agua"],
            "title": "Resonancia afectiva · Empatía profunda y lenguaje silencioso",
            "natural_flow": (
                "Dos sensibilidades de Agua suelen percibir el clima emocional del otro sin necesidad de "
                "grandes explicaciones. Esta combinación favorece la ternura, la intimidad creativa y el "
                "acompañamiento cálido en momentos delicados."
            ),
            "growth_edge": (
                "Cuando ambos absorben el malestar ajeno o dan por hecho que el otro «debería adivinar» "
                "lo que necesitan, pueden acumularse silencios o susceptibilidades evitables."
            ),
            "care_tip": (
                "Nombrar las necesidades con palabras sencillas y cuidar momentos de aire fresco y "
                "actividad práctica para no quedar atrapados en un mismo estado de ánimo."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Aire", "Fuego"): _with_sources(
        {
            "elements": ["Fuego", "Aire"],
            "title": "Chispa y oxígeno · Inspiración mutua y horizonte compartido",
            "natural_flow": (
                "En la tradición clásica y psicológica (Ptolomeo, Arroyo), Fuego y Aire se potencian con "
                "naturalidad: el Aire aporta perspectiva, palabras e ideas nuevas; el Fuego aporta calor, "
                "decisión y empuje para volverlas realidad."
            ),
            "growth_edge": (
                "Con tanto entusiasmo y conversación pueden multiplicarse los planes sin tiempo suficiente "
                "para el descanso emocional o los detalles logísticos del día a día."
            ),
            "care_tip": (
                "Celebrar la lluvia de ideas, elegir una o dos prioridades concretas por vez y cuidar "
                "espacios tranquilos donde también quepa la vulnerabilidad."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Agua", "Tierra"): _with_sources(
        {
            "elements": ["Tierra", "Agua"],
            "title": "Tierra fértil · Cuidado concreto y ternura que arraiga",
            "natural_flow": (
                "Tierra y Agua forman una alianza clásica de fertilidad y sostén: la Tierra ofrece calma, "
                "estructura y presencia confiable; el Agua aporta calidez, intuición y riqueza afectiva "
                "que da alma a lo cotidiano."
            ),
            "growth_edge": (
                "Si aparece el estrés, la Tierra puede refugiarse en soluciones demasiado prácticas mientras "
                "el Agua busca primero sentirse escuchada y comprendida."
            ),
            "care_tip": (
                "Validar primero la emoción y buscar soluciones después: juntos combinan sensibilidad y "
                "sentido común de forma admirable."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Fuego", "Tierra"): _with_sources(
        {
            "elements": ["Fuego", "Tierra"],
            "title": "Impulso y estructura · Aprender a danzar a dos velocidades",
            "natural_flow": (
                "Lo que a primera vista parece distinto suele ser una complementariedad muy fecunda: el "
                "Fuego aporta visión, valentía y arranque; la Tierra ofrece criterio, paciencia y recursos "
                "para que las buenas ideas no se queden a mitad de camino."
            ),
            "growth_edge": (
                "Pueden diferir en el ritmo: al Fuego a veces la cautela le parece freno, y a la Tierra la "
                "prisa le puede generar inseguridad. No es incompatibilidad, sino dos tempos distintos."
            ),
            "care_tip": (
                "Reconocer el valor del ritmo ajeno: acordar cuándo conviene arriesgar un poco y cuándo "
                "conviene revisar los detalles con calma."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Agua", "Fuego"): _with_sources(
        {
            "elements": ["Fuego", "Agua"],
            "title": "Vapor creativo · Pasión franca y sensibilidad profunda",
            "natural_flow": (
                "Fuego y Agua comparten intensidad y entrega emocional, aunque la expresan de forma "
                "distinta. Bien cuidados, se enriquecen muchísimo: el Fuego anima al Agua a confiar en su "
                "fuerza, y el Agua enseña al Fuego a escuchar matices afectivos."
            ),
            "growth_edge": (
                "La franqueza directa del Fuego puede sentirse brusca para el Agua, mientras que el "
                "repliegue silencioso del Agua puede desconcertar al Fuego."
            ),
            "care_tip": (
                "Cuidar el tono al decir verdades importantes y avisar con cariño cuando alguno necesita "
                "un rato para procesar lo que siente."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Aire", "Tierra"): _with_sources(
        {
            "elements": ["Tierra", "Aire"],
            "title": "Plano y taller · Ideas claras que encuentran forma real",
            "natural_flow": (
                "Aire y Tierra forman un equipo excelente cuando se respetan: el Aire imagina caminos "
                "alternativos, comunica y abre perspectivas; la Tierra evalúa qué es viable y convierte "
                "las buenas conversaciones en hechos duraderos."
            ),
            "growth_edge": (
                "El Aire puede sentir que la Tierra es demasiado prudente, y la Tierra puede percibir al "
                "Aire como cambiante o poco concreto si no se acuerdan expectativas claras."
            ),
            "care_tip": (
                "Distinguir cuándo están explorando ideas en voz alta y cuándo están tomando una decisión "
                "práctica definitiva."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
    ("Agua", "Aire"): _with_sources(
        {
            "elements": ["Aire", "Agua"],
            "title": "Mente y corazón · Traducir emociones en diálogo sereno",
            "natural_flow": (
                "Aire y Agua se ayudan a ver el mundo de forma más completa: el Aire aporta perspectiva y "
                "claridad cuando una emoción abruma; el Agua aporta calidez, intuición y profundidad "
                "humana a las ideas."
            ),
            "growth_edge": (
                "Frente a un conflicto, el Aire tiende a buscar argumentos lógicos mientras el Agua busca "
                "conexión afectiva; si no se nota esa diferencia, ambos pueden sentirse poco escuchados."
            ),
            "care_tip": (
                "Acordar un lenguaje puente: dar primero espacio al sentir y luego conversar con calma "
                "para ordenar juntos lo ocurrido."
            ),
        },
        _SYNASTRY_SOURCES,
    ),
}


def get_synastry_element_pairing(el_a: str, el_b: str) -> dict:
    """Devuelve la ficha constructiva para cualquier par de elementos (sin importar el orden)."""
    norm_a = _normalize_element(el_a)
    norm_b = _normalize_element(el_b)
    key = tuple(sorted((norm_a, norm_b)))
    return SYNASTRY_ELEMENT_PAIRINGS[key]


def build_synastry_summary(
    el_a: str,
    el_b: str,
    harmonic_count: int,
    dynamic_count: int,
) -> dict:
    """Construye una síntesis respetuosa y no determinista de sinastría entre dos personas."""
    norm_a = _normalize_element(el_a)
    norm_b = _normalize_element(el_b)
    pairing = get_synastry_element_pairing(norm_a, norm_b)

    harm = max(0, int(harmonic_count))
    dyn = max(0, int(dynamic_count))

    if harm == 0 and dyn == 0:
        aspect_balance_note = (
            "En esta comparación no predominan aspectos mayores cerrados entre las cartas, lo que en "
            "lectura humanista deja amplio margen para que cada persona conserve su propio espacio y "
            "construya el vínculo a partir de elecciones conscientes."
        )
    elif harm > dyn:
        aspect_balance_note = (
            f"Se observan más aspectos fluidos ({harm}) que dinámicos ({dyn}): eso simboliza puntos "
            "de entendimiento espontáneo y comodidad mutua. El cuidado saludable consiste en no dar "
            "esa facilidad por sentada y seguir cultivando conversación activa."
        )
    elif dyn > harm:
        aspect_balance_note = (
            f"Predominan los aspectos dinámicos ({dyn}) sobre los fluidos ({harm}): lejos de indicar "
            "«incompatibilidad», la astrología humanista (Rudhyar) los lee como motores de aprendizaje, "
            "atracción por contraste y diálogo consciente que invitan a negociar acuerdos claros."
        )
    else:
        aspect_balance_note = (
            f"El balance entre aspectos fluidos ({harm}) y dinámicos ({dyn}) es equilibrado: combina "
            "espacios de refugio natural con retos estimulantes que mantienen viva la evolución del "
            "vínculo."
        )

    summary = (
        f"La combinación de {norm_a} y {norm_b} ({pairing['title']}) sugiere un encuentro donde "
        f"{pairing['natural_flow'][0].lower()}{pairing['natural_flow'][1:]} "
        f"{aspect_balance_note}"
    )

    critical_note = (
        "Nota de pensamiento crítico (Forer 1949; Carlson 1985): ninguna combinación de elementos ni "
        "recuento de aspectos determina el éxito o fracaso de una relación. La sinastría funciona "
        "como disparador de conversación respetuosa; lo decisivo siempre son el trato diario, la "
        "empatía y los acuerdos reales entre personas."
    )

    return _with_sources(
        {
            "elements": [norm_a, norm_b],
            "pairing_title": pairing["title"],
            "title": pairing["title"],
            "summary": summary,
            "natural_flow": pairing["natural_flow"],
            "growth_edge": pairing["growth_edge"],
            "aspect_balance_note": aspect_balance_note,
            "care_tip": pairing["care_tip"],
            "critical_note": critical_note,
            "harmonic_count": harm,
            "dynamic_count": dyn,
        },
        _SYNASTRY_SOURCES,
    )


# ---------------------------------------------------------------------------
# 6. Cuatro pilares editoriales permanentes del Almanaque Vivo
# ---------------------------------------------------------------------------

LIVING_ALMANAC_PILLARS: list[dict] = [
    _with_sources(
        {
            "id": "vedic_jyotish",
            "title": "Mirada Védica (Jyotish) · El pulso de la Luna y las 27 Nakshatras",
            "tradition": "Astrología védica sidérea",
            "epistemology_note": (
                "Cálculo sidéreo verificable (Swiss Ephemeris con Ayanamsa Lahiri) leído desde el "
                "marco cultural del Brihat Parashara Hora Shastra."
            ),
            "body": (
                "Mientras la astrología occidental tropical sigue las estaciones solares, el Jyotish "
                "clásico corrige la precesión de los equinoccios para referirse al fondo estelar y "
                "coloca a la Luna en el centro de la experiencia cotidiana. Cada día, la Luna recorre una "
                "de las 27 Nakshatras (mansiones lunares), ofreciendo una metáfora poética sobre el ánimo "
                "del día, la atención mental y el ritmo del descanso."
            ),
            "daily_question": (
                "¿Qué ritmo emocional te pide hoy más cuidado y en qué actividad sientes mayor claridad "
                "mental?"
            ),
        },
        ["BPHS", "SWISS"],
    ),
    _with_sources(
        {
            "id": "chinese_bazi",
            "title": "Mirada China (BaZi) · Estaciones solares y Cinco Movimientos (Wu Xing)",
            "tradition": "Metafísica china clásica",
            "epistemology_note": (
                "Basado en la longitud solar astronómica de los términos solares (Jieqi) y la tradición "
                "clásica Ziping BaZi."
            ),
            "body": (
                "Más allá del horóscopo popular por año de nacimiento, el sistema Ziping BaZi observa "
                "cuatro pilares temporales construidos sobre el calendario solar sexagenario y el "
                "equilibrio dinámico de los Cinco Movimientos: Madera, Fuego, Tierra, Metal y Agua. Su "
                "sabiduría práctica no busca etiquetar un destino fijo, sino preguntarse qué cualidad "
                "falta o sobra hoy para recuperar armonía."
            ),
            "daily_question": (
                "¿Qué cualidad te ayudaría a equilibrar tu jornada hoy: arranque (Madera), calidez "
                "(Fuego), pausa (Tierra), orden (Metal) o fluidez (Agua)?"
            ),
        },
        ["BAZI-ZIPING", "SWISS"],
    ),
    _with_sources(
        {
            "id": "symbolic_tarot",
            "title": "Espejo Simbólico (Tarot) · Iconografía para hacerse mejores preguntas",
            "tradition": "Tarot Rider-Waite-Smith",
            "epistemology_note": (
                "Lenguaje iconográfico y psicológico (A. E. Waite y Pamela Colman Smith, 1910; "
                "Rachel Pollack, 1980; Jodorowsky y Costa, 2004) en clave reflexiva no adivinatoria."
            ),
            "body": (
                "Las imágenes de la baraja Rider-Waite-Smith condensan escenas universales de cambio, "
                "decisión, espera, vínculo y aprendizaje. En el almanaque diario de AstroLab Open, sacar "
                "una carta no pretende predecir el futuro: funciona como un disparador visual que te "
                "ayuda a nombrar intuiciones, ver un problema desde otro ángulo y abrir una conversación "
                "honesta contigo mismo."
            ),
            "daily_question": (
                "Si la escena de tu carta del día fuera un consejo amable para hoy, ¿qué detalle concreto "
                "llamaría primero tu atención?"
            ),
        },
        ["WAI-1910", "POL-1980", "JOD-2004", "RUD-1936"],
    ),
    _with_sources(
        {
            "id": "critical_thinking",
            "title": "Brújula Crítica · Efemérides reales, fuentes abiertas y efecto Forer",
            "tradition": "Pensamiento crítico y ciencia",
            "epistemology_note": (
                "Marco epistemológico transparente basado en astronomía computacional (JPL DE431, "
                "IAU/NASA, Kepler 1610) y psicología cognitiva (Forer 1949; Carlson 1985)."
            ),
            "body": (
                "Disfrutar de las tradiciones simbólicas es plenamente compatible con mantener el rigor "
                "intelectual. Por eso separamos siempre el cálculo astronómico verificable de la "
                "interpretación cultural, recordamos la postura antifatalista de Kepler (1610) y el efecto "
                "Barnum/Forer —nuestra tendencia a aceptar descripciones genéricas como si fueran únicas— "
                "y te invitamos a contrastar tus notas diarias con calma, curiosidad y criterio propio."
            ),
            "daily_question": (
                "De lo que leíste hoy, ¿qué te impulsó a una reflexión genuina y qué prefieres dejar en "
                "cuarentena crítica?"
            ),
        },
        ["EPIST-FORER", "KEP-1609", "IAU-NASA", "SWISS"],
    ),
]


# ---------------------------------------------------------------------------
# 7. Guías serenas de grandes ciclos y retornos planetarios de vida
# ---------------------------------------------------------------------------

LIFE_CYCLE_GUIDES: dict[str, dict] = {
    "retorno_saturno": _with_sources(
        {
            "id": "retorno_saturno",
            "planet": "Saturno",
            "title": "Retorno de Saturno (~29,5 y ~59 años) · Madurez, oficio y estructura propia",
            "cycle_years": "~29,5 años",
            "typical_ages": "Primer retorno entre los 28 y 30 años; segundo retorno entre los 57 y 60 años.",
            "astronomy": (
                "Saturno completa una órbita alrededor del Sol cada 29,46 años terrestres según las efemérides "
                "astronómicas (Swiss Ephemeris / IAU-NASA). Cuando vuelve al mismo signo y grado eclíptico que "
                "ocupaba el día de tu nacimiento se produce el llamado Retorno de Saturno; debido a sus bucles "
                "retrógrados aparentes, suele rozar ese grado entre una y tres veces a lo largo de unos meses."
            ),
            "psychological_meaning": (
                "Pese a su fama dramática en redes sociales, autores de referencia como Liz Greene (1976), "
                "Robert Hand (1976), Dane Rudhyar (1936) y Bernadette Brady (1992) coinciden en que el Retorno "
                "de Saturno no es un castigo ni una crisis inevitable. Simboliza un umbral natural de madurez "
                "en el que contrastamos qué expectativas eran heredadas (familia, entorno, inercia) y qué "
                "compromisos elegimos sostener de verdad. El primer retorno (~29 años) suele invitar a construir "
                "autonomía adulta; el segundo (~59 años) a destilar sabiduría, legado y prioridades esenciales."
            ),
            "everyday_experience": (
                "En la vida práctica suele coincidir con preguntas muy concretas: ¿este trabajo o relación "
                "sigue teniendo sentido a diez años vista?, ¿qué límites necesito aprender a poner para "
                "cuidar mi energía?, ¿qué oficio quiero dominar con paciencia? Lejos de derrumbar lo que "
                "funciona, Saturno suele consolidar aquello en lo que has puesto constancia honesta y mostrar "
                "con claridad lo que ya pide reorganizarse."
            ),
            "reflection_prompt": (
                "¿Qué estructura o compromiso de tu vida actual sientes realmente tuyo, y qué carga antigua "
                "podrías rediseñar con calma y realismo?"
            ),
        },
        ["SWISS", "IAU-NASA", "GRE-1976", "HAN-1976", "BRA-1992", "RUD-1936"],
    ),
    "retorno_jupiter": _with_sources(
        {
            "id": "retorno_jupiter",
            "planet": "Júpiter",
            "title": "Retorno de Júpiter (~11,9 años) · Horizonte renovado y ciclo de crecimiento",
            "cycle_years": "~11,86 años",
            "typical_ages": "Aproximadamente a los 12, 24, 36, 48, 60 y 72 años.",
            "astronomy": (
                "Júpiter, el mayor planeta del Sistema Solar, recorre los 360° de la eclíptica en 11,86 años "
                "(permaneciendo alrededor de un año en cada signo). Cada doce años regresa con precisión a la "
                "longitud eclíptica que tenía al nacer, abriendo una nueva vuelta completa de su ciclo sinódico "
                "y orbital."
            ),
            "psychological_meaning": (
                "En la lectura de ciclos de Robert Hand (1976), Bernadette Brady (1992) y Dane Rudhyar (1936), "
                "el Retorno de Júpiter señala una renovación de la confianza, la curiosidad y el sentido de "
                "propósito. No garantiza golpes de suerte pasivos ni resultados mágicos: simboliza una ventana "
                "fértil en la que resulta más natural ampliar horizontes, estudiar, viajar, enseñar o probar "
                "proyectos más ambiciosos que en la década anterior."
            ),
            "everyday_experience": (
                "Cotidianamente suele sentirse como un aire nuevo: ganas de cambiar de escala en un proyecto, "
                "retomar una formación largamente postergada o rodearte de conversaciones más estimulantes. "
                "El único matiz práctico que recuerda la tradición es cuidar la medida: entusiasmarse con "
                "tantas posibilidades a la vez que cueste elegir cuáles dos o tres merecen dedicación real."
            ),
            "reflection_prompt": (
                "¿Qué experiencia, aprendizaje o horizonte nuevo te entusiasmaría sembrar para los próximos "
                "doce años?"
            ),
        },
        ["SWISS", "IAU-NASA", "HAN-1976", "BRA-1992", "RUD-1936", "GRE-1976"],
    ),
    "retorno_nodos": _with_sources(
        {
            "id": "retorno_nodos",
            "planet": "Nodos Lunares",
            "title": "Retorno de Nodos Lunares (~18,6 años) · Reorientación de rumbo y etapas vitales",
            "cycle_years": "~18,6 años",
            "typical_ages": "Alrededor de los 18–19, 37, 55–56 y 74 años (y retornos inversos a los ~28, ~46 y ~65).",
            "astronomy": (
                "Los Nodos Lunares (Norte y Sur) no son cuerpos físicos, sino los dos puntos matemáticos donde "
                "la órbita inclinada de la Luna (~5,14°) cruza el plano de la eclíptica terrestre; su alineación "
                "con las lunas nuevas y llenas produce los eclipses solares y lunares. Por efecto gravitacional, "
                "este eje retrocede lentamente alrededor del zodíaco completando un giro cada 18,6 años."
            ),
            "psychological_meaning": (
                "En astrología humanista y contemporánea de ciclos (Rudhyar, Brady, Greene, Hand), el retorno "
                "del eje nodal marca puntos de inflexión tranquilos pero memorables: momentos donde notas que "
                "ciertos hábitos cómodos (asociados simbólicamente al Nodo Sur) ya se te quedaron pequeños y "
                "sientes el llamado de explorar cualidades nuevas y menos transitadas (Nodo Norte). A los 18–19 "
                "años suele coincidir con el paso a la vida adulta; a los 37 o 56 con ajustes profundos de "
                "vocación, vínculos o estilo de vida."
            ),
            "everyday_experience": (
                "Más que sucesos impuestos desde fuera, en la vida diaria suele percibirse como una sensación "
                "clara de «etapa cumplida»: amistades, rutinas o formas de trabajar que antes encajaban dejan "
                "de resonar, y aparecen intereses o encuentros que te invitan a salir de tu zona habitual con "
                "curiosidad y realismo."
            ),
            "reflection_prompt": (
                "¿Qué habilidad nueva te gustaría cultivar en esta etapa, apoyándote en lo que ya sabes hacer "
                "bien sin quedarte atrapado en la rutina?"
            ),
        },
        ["SWISS", "IAU-NASA", "BRA-1992", "RUD-1936", "HAN-1976", "GRE-1976"],
    ),
}


def list_life_cycle_guides() -> list[dict]:
    """Devuelve las guías serenas de los grandes retornos de vida en orden cronológico."""
    return [
        LIFE_CYCLE_GUIDES["retorno_jupiter"],
        LIFE_CYCLE_GUIDES["retorno_nodos"],
        LIFE_CYCLE_GUIDES["retorno_saturno"],
    ]

