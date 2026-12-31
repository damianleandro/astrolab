"""Mazo completo de los 22 Arcanos Mayores en español con enfoque reflexivo y fuentes claras.

Sustituye la dependencia frágil de traducir en vivo 5 cartas en inglés, asegurando
disponibilidad inmediata, rigor iconográfico (Rider-Waite-Smith, A. E. Waite 1910)
y una lectura no fatalista pensada para la reflexión personal.
"""

from __future__ import annotations

import random

from src.core.sources import resolve_sources

MAJOR_ARCANA: list[dict] = [
    {
        "number": 0,
        "roman": "0",
        "name": "El Loco",
        "archetype": "Comienzo libre y confianza",
        "astro_link": "Urano / Aire",
        "upright": "Apertura genuina a una etapa nueva, curiosidad sin prejuicios y valentía para dar el primer paso ligero de equipaje.",
        "reversed": "Invitación a mirar bien por dónde pisas antes de saltar, o a detectar si el miedo al ridículo te impide empezar.",
        "question": "¿Qué novedad te atrae hoy y qué pequeño paso prudente puedes dar para explorarla?",
        "imagery": "Un viajero al borde del risco con una rosa blanca y un pequeño atado: símbolo del potencial aún no condicionado.",
    },
    {
        "number": 1,
        "roman": "I",
        "name": "El Mago",
        "archetype": "Iniciativa y recursos disponibles",
        "astro_link": "Mercurio",
        "upright": "Ya cuentas sobre la mesa con las herramientas necesarias (mente, voluntad, afecto y acción) para dar forma a una idea.",
        "reversed": "Dispersión de energía, dudas sobre tu propia capacidad o intentos de forzar un resultado sin foco claro.",
        "question": "¿Qué habilidad tuya está lista para ponerse en práctica hoy mismo?",
        "imagery": "Sobre la mesa descansan los cuatro palos (copa, espada, basto y oro) bajo el signo del infinito: foco consciente.",
    },
    {
        "number": 2,
        "roman": "II",
        "name": "La Suma Sacerdotisa",
        "archetype": "Intuición y escucha silenciosa",
        "astro_link": "Luna",
        "upright": "Momento de observar más que de empujar. La respuesta madura en la pausa, los sueños y la percepción serena.",
        "reversed": "Desconexión de tu criterio interior por ruido externo, o información importante que aún no se ha puesto sobre la mesa.",
        "question": "¿Qué sabes ya en silencio, aunque todavía no lo hayas dicho en voz alta?",
        "imagery": "Sentada entre dos columnas (B y J, dualidad) frente a un velo de granadas: sabiduría receptiva.",
    },
    {
        "number": 3,
        "roman": "III",
        "name": "La Emperatriz",
        "archetype": "Creatividad, cuidado y abundancia",
        "astro_link": "Venus",
        "upright": "Época fértil para nutrir proyectos, cuidar el cuerpo, disfrutar la belleza cotidiana y dejar crecer las cosas a su ritmo natural.",
        "reversed": "Cuidar demasiado a otros olvidándote de ti, o bloqueo creativo por exigencia excesiva.",
        "question": "¿Qué necesita hoy cuidado paciente en lugar de presión?",
        "imagery": "Rodeada de trigo maduro y agua corriente con el símbolo de Venus: fecundidad y arraigo sensorial.",
    },
    {
        "number": 4,
        "roman": "IV",
        "name": "El Emperador",
        "archetype": "Estructura, criterio y límites",
        "astro_link": "Aries",
        "upright": "Estabilidad construida con orden, responsabilidad clara y decisiones firmes que protegen lo importante.",
        "reversed": "Rigidez excesiva, necesidad de controlarlo todo o falta de una estructura básica que te sostenga.",
        "question": "¿Qué límite claro o rutina sencilla te daría más tranquilidad esta semana?",
        "imagery": "Trono de piedra esculpido con carneros: autoridad serena y organización duradera.",
    },
    {
        "number": 5,
        "roman": "V",
        "name": "El Hierofante",
        "archetype": "Tradición, aprendizaje y valores",
        "astro_link": "Tauro",
        "upright": "Valor de estudiar con rigor, apoyarse en mentores confiables y honrar principios éticos compartidos.",
        "reversed": "Cuestionamiento sano de costumbres heredadas que ya no encajan con tu realidad actual.",
        "question": "¿De qué maestro, libro o comunidad te gustaría aprender con más profundidad?",
        "imagery": "Dos llaves cruzadas al pie del sitial: puente entre conocimiento transmitido y comprensión propia.",
    },
    {
        "number": 6,
        "roman": "VI",
        "name": "Los Enamorados",
        "archetype": "Elección consciente y afinidad",
        "astro_link": "Géminis",
        "upright": "Armonía que nace de elegir desde tus valores auténticos — tanto en vínculos como en decisiones personales clave.",
        "reversed": "Indecisión prolongada, conflicto entre lo que deseas y lo que esperan otros, o necesidad de mayor coherencia.",
        "question": "¿Qué elección hoy sería más fiel a quien quieres ser?",
        "imagery": "Dos figuras bajo un sol radiante: en la tradición de Waite simboliza tanto el vínculo como la encrucijada moral.",
    },
    {
        "number": 7,
        "roman": "VII",
        "name": "El Carro",
        "archetype": "Dirección, impulso y autodominio",
        "astro_link": "Cáncer",
        "upright": "Avance decidido al coordinar fuerzas opuestas hacia una meta nítida. Confianza en tu capacidad de conducir el proceso.",
        "reversed": "Sensación de tirar en dos direcciones a la vez o apuro por acelerar sin haber fijado el rumbo.",
        "question": "¿Cuál es la prioridad concreta que merece toda tu dirección esta semana?",
        "imagery": "Dos esfinges (blanca y negra) guiadas sin riendas físicas: dominio por claridad interior.",
    },
    {
        "number": 8,
        "roman": "VIII",
        "name": "La Fuerza",
        "archetype": "Coraje sereno y templanza",
        "astro_link": "Leo",
        "upright": "Firmeza amable: integrar impulsos intensos mediante paciencia, compasión y presencia tranquila, nunca por fuerza bruta.",
        "reversed": "Agotamiento emocional, duda de ti mismo o impaciencia frente a un proceso que pide suavidad.",
        "question": "¿Dónde puedes responder con firmeza tranquila en lugar de dureza o retirada?",
        "imagery": "Una figura serena acaricia suavemente las fauces de un león bajo el símbolo del infinito.",
    },
    {
        "number": 9,
        "roman": "IX",
        "name": "El Ermitaño",
        "archetype": "Introspección y farol propio",
        "astro_link": "Virgo",
        "upright": "Pausa voluntaria para pensar sin prisa, filtrar opiniones ajenas y encontrar una verdad sobria y propia.",
        "reversed": "Aislamiento prolongado que se vuelve soledad, o resistencia a tomar un descanso reflexivo necesario.",
        "question": "¿Qué claridad aparecería si te regalaras una hora sin pantallas ni interrupciones?",
        "imagery": "Sostiene una linterna que ilumina solo los próximos pasos: suficiente para caminar con lucidez.",
    },
    {
        "number": 10,
        "roman": "X",
        "name": "La Rueda de la Fortuna",
        "archetype": "Ciclos y cambio de etapa",
        "astro_link": "Júpiter",
        "upright": "Giro de ciclo y movimiento externo: reconocer qué cambia alrededor y mantener el centro estable mientras la rueda gira.",
        "reversed": "Resistencia a un cambio inevitable o repetición de un hábito antiguo que pide una respuesta distinta.",
        "question": "¿Qué etapa está cambiando a tu alrededor y cómo puedes acompañarla con flexibilidad?",
        "imagery": "Rueda con letras TARO/ROTA rodeada por los cuatro signos fijos: permanencia en medio del cambio.",
    },
    {
        "number": 11,
        "roman": "XI",
        "name": "La Justicia",
        "archetype": "Equilibrio, verdad y causa–efecto",
        "astro_link": "Libra",
        "upright": "Claridad objetiva, acuerdos justos y responsabilidad honesta por las consecuencias de tus decisiones.",
        "reversed": "Desbalance entre lo que das y recibes, o postergación de una conversación franca y necesaria.",
        "question": "¿Qué decisión sería la más justa tanto para los demás como para ti?",
        "imagery": "Balanza y espada recta en equilibrio simétrico: discernimiento imparcial.",
    },
    {
        "number": 12,
        "roman": "XII",
        "name": "El Colgado",
        "archetype": "Cambio de perspectiva y pausa fértil",
        "astro_link": "Neptuno / Agua",
        "upright": "Detenerse a mirar una situación desde otro ángulo revela soluciones invisibles cuando intentabas forzarla.",
        "reversed": "Estancamiento innecesario o esperar a que todo se resuelva solo cuando ya viste la lección.",
        "question": "¿Cómo se vería este mismo problema si lo miraras desde el punto de vista opuesto?",
        "imagery": "Suspendido serenamente con un halo luminoso alrededor de la cabeza: comprensión a través de la pausa.",
    },
    {
        "number": 13,
        "roman": "XIII",
        "name": "La Muerte",
        "archetype": "Cierre de ciclo y renovación",
        "astro_link": "Escorpio",
        "upright": "Fin natural de una etapa, hábito o identidad que ya dio su fruto, abriendo espacio limpio para lo nuevo (nunca literal).",
        "reversed": "Aferrarse por costumbre a algo que ya terminó, alargando el desgaste de la transición.",
        "question": "¿Qué necesitas despedir con gratitud para que algo nuevo pueda respirar?",
        "imagery": "En el horizonte ya asoma el sol naciente entre dos torres: todo final prepara un amanecer.",
    },
    {
        "number": 14,
        "roman": "XIV",
        "name": "La Templanza",
        "archetype": "Alquimia, mesura y síntesis",
        "astro_link": "Sagitario",
        "upright": "Integración paciente de elementos distintos en la proporción justa. Ritmo sano, moderación y recuperación de armonía.",
        "reversed": "Excesos, impaciencia o sensación de ir de un extremo al otro sin encontrar el punto medio.",
        "question": "¿Qué dos aspectos de tu vida necesitan combinarse hoy con más mesura?",
        "imagery": "Un pie en tierra y otro en el agua, trasvasando líquido entre dos copas: equilibrio dinámico.",
    },
    {
        "number": 15,
        "roman": "XV",
        "name": "El Diablo",
        "archetype": "Apegos, sombra y lucidez sobre ataduras",
        "astro_link": "Capricornio",
        "upright": "Invita a mirar con humor y honestidad los hábitos, miedos o dependencias que parecen atarte (las cadenas suelen estar flojas).",
        "reversed": "Momento de despertar y soltar un condicionamiento, una relación desigual o una rutina que te restaba libertad.",
        "question": "¿Qué 'obligación' que sientes hoy es en realidad una atadura que podrías aflojar?",
        "imagery": "En Rider-Waite las cadenas alrededor de los cuellos son amplias y podrían retirarse voluntariamente.",
    },
    {
        "number": 16,
        "roman": "XVI",
        "name": "La Torre",
        "archetype": "Verdad súbita y liberación de lo frágil",
        "astro_link": "Marte",
        "upright": "Caída de una suposición falsa o estructura demasiado estrecha: aunque sacude, despeja el terreno para construir sobre roca.",
        "reversed": "Postergar un cambio evidente por miedo al sacudón, o procesar internamente una revelación importante.",
        "question": "¿Qué idea o plan rígido ya no se sostiene y te aliviaría reconstruir de forma más honesta?",
        "imagery": "Un relámpago corona la torre: símbolo de revelación repentina que derrumba lo artificial.",
    },
    {
        "number": 17,
        "roman": "XVII",
        "name": "La Estrella",
        "archetype": "Esperanza serena y orientación",
        "astro_link": "Acuario",
        "upright": "Calma después de la tormenta, renovación de la confianza, inspiración auténtica y sentido de propósito limpio.",
        "reversed": "Cansancio que nubla el ánimo: recordatorio de volver a lo sencillo que reaviva tu ilusión.",
        "question": "¿Qué horizonte luminoso te recuerda para qué haces lo que haces?",
        "imagery": "Una estrella central y siete menores sobre aguas calmas: claridad y guía interior.",
    },
    {
        "number": 18,
        "roman": "XVIII",
        "name": "La Luna",
        "archetype": "Imaginación, incertidumbre y profundidad",
        "astro_link": "Piscis",
        "upright": "Tramo donde no todo está iluminado aún: excelente para la creatividad y los sueños, pero pide no sacar conclusiones precipitadas por miedo.",
        "reversed": "La niebla empieza a despejarse; las sospechas o confusiones se aclaran con hechos concretos.",
        "question": "¿Qué parte de tu inquietud actual es un hecho real y qué parte es imaginación anticipada?",
        "imagery": "Sendero entre dos torres bajo luz lunar: aprender a caminar con calma aunque el mapa no esté completo.",
    },
    {
        "number": 19,
        "roman": "XIX",
        "name": "El Sol",
        "archetype": "Claridad, vitalidad y alegría simple",
        "astro_link": "Sol",
        "upright": "Época de transparencia, energía renovada, disfrute genuino y confianza en mostrarte tal cual eres.",
        "reversed": "Alegría disponible pero temporalmente opacada por cansancio o autocrítica; vuelve a celebrar avances pequeños.",
        "question": "¿Qué motivo concreto de gratitud o alegría merece celebrarse hoy?",
        "imagery": "Girasoles abiertos bajo un sol franco: sencillez, calor y verdad sin dobleces.",
    },
    {
        "number": 20,
        "roman": "XX",
        "name": "El Juicio",
        "archetype": "Despertar, balance y llamado interior",
        "astro_link": "Plutón",
        "upright": "Momento de recapitulación lúcida: perdonar errores pasados, reconocer cuánto creciste y responder a una vocación más madura.",
        "reversed": "Autocrítica severa que impide pasar página o postergar una decisión que ya sientes clara.",
        "question": "Si miraras el último año con compasión y honestidad, ¿qué aprendizaje central destacarías?",
        "imagery": "Figuras que se elevan al oír una llamada clara: renovación de propósito.",
    },
    {
        "number": 21,
        "roman": "XXI",
        "name": "El Mundo",
        "archetype": "Plenitud, cierre logrado e integración",
        "astro_link": "Saturno",
        "upright": "Culminación armónica de un ciclo: integrar lo aprendido, honrar tus logros y prepararte para una escala nueva.",
        "reversed": "Un ciclo casi completo al que le falta un último cierre concreto o un gesto de reconocimiento.",
        "question": "¿Qué proyecto o etapa merece un cierre consciente antes de abrir el siguiente capítulo?",
        "imagery": "Corona de laurel rodeada por los cuatro elementos en equilibrio: totalidad alcanzada.",
    },
]

SPREAD_POSITIONS: dict[int, list[str]] = {
    1: ["Espejo del día"],
    3: ["Situación actual", "Desafío o aprendizaje", "Consejo reflexivo"],
}


def draw_tarot(count: int = 3, allow_reversed: bool = True) -> dict:
    """Draw 1 or 3 Major Arcana cards in Spanish with reflective prompts and sources."""
    safe_count = max(1, min(int(count), 5))
    chosen = random.sample(MAJOR_ARCANA, safe_count)
    labels = SPREAD_POSITIONS.get(safe_count, [f"Carta {i + 1}" for i in range(safe_count)])

    cards_out = []
    for idx, card in enumerate(chosen):
        is_reversed = allow_reversed and (random.random() < 0.35)
        cards_out.append(
            {
                "position": labels[idx],
                "number": card["number"],
                "roman": card["roman"],
                "name": card["name"],
                "orientation": "Invertida" if is_reversed else "Al derecho",
                "is_reversed": is_reversed,
                "archetype": card["archetype"],
                "astro_link": card["astro_link"],
                "reading": card["reversed"] if is_reversed else card["upright"],
                "question": card["question"],
                "imagery": card["imagery"],
            }
        )

    return {
        "deck": "Arcanos Mayores (Tradición Rider-Waite-Smith)",
        "approach_note": (
            "El Tarot se presenta aquí como una herramienta simbólica de reflexión personal — no como "
            "adivinación fatalista — basada en la iconografía clásica de A. E. Waite y Pamela Colman Smith (1910)."
        ),
        "cards": cards_out,
        "sources": resolve_sources(["WAI-1910", "EPIST-FORER"]),
    }
