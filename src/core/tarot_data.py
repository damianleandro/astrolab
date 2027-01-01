"""Mazo completo de los 22 Arcanos Mayores en español con enfoque reflexivo y fuentes claras.

Ofrece disponibilidad inmediata, rigor iconográfico (Rider-Waite-Smith, A. E. Waite y
Pamela Colman Smith, 1910) y una lectura psicológica no fatalista apoyada en Rachel
Pollack (1980) y Alejandro Jodorowsky & Marianne Costa (2004), pensada para el diálogo
interior y la reflexión personal.
"""

from __future__ import annotations

import random
from pathlib import Path

from src.core.sources import resolve_sources

_TAROT_CARD_SOURCES = ["WAI-1910", "POL-1980", "JOD-2004"]
TAROT_IMG_DIR = Path(__file__).resolve().parent.parent / "app" / "static" / "img" / "tarot"


def resolve_card_artwork(number: int) -> tuple[str, str]:
    """Return (image_url, artwork_source) checking whether Nano Banana .webp exists, else .svg."""
    stem = f"{int(number):02d}"
    if (TAROT_IMG_DIR / f"{stem}.webp").exists():
        return f"/static/img/tarot/{stem}.webp", "Nano Banana 3 (Gemini)"
    return f"/static/img/tarot/{stem}.svg", "Grabado vectorial AstroLab"

MAJOR_ARCANA: list[dict] = [
    {
        "number": 0,
        "roman": "0",
        "name": "El Loco",
        "image_url": "/static/img/tarot/00.webp",
        "archetype": "Comienzo libre y confianza",
        "astro_link": "Urano / Aire",
        "upright": "Apertura genuina a una etapa nueva, curiosidad sin prejuicios y valentía para dar el primer paso ligero de equipaje.",
        "reversed": "Invitación a mirar bien por dónde pisas antes de saltar, o a detectar si el miedo al ridículo te impide empezar.",
        "extended_meaning": (
            "En la lectura psicológica de Rachel Pollack y el espejo simbólico de Jodorowsky y Costa, El Loco "
            "lleva el número cero porque representa el espacio abierto antes de que exista un guion fijo. No "
            "habla de imprudencia ciega, sino de esa chispa vital que se atreve a aprender algo desde cero sin "
            "dejarse paralizar por lo que «debería» ocurrir. En la vida cotidiana aparece cuando cambias de "
            "oficio, inicias un viaje distinto o te permites mirar un problema conocido con ojos de principiante. "
            "Su sabiduría recuerda que equivocarse sobre la marcha forma parte natural de explorar territorio nuevo."
        ),
        "light_and_shadow": {
            "light": "Frescura, curiosidad honesta, confianza para probar caminos nuevos y ligereza emocional.",
            "shadow": "Impulsividad que ignora señales básicas de cuidado, o dispersión que evita comprometerse.",
        },
        "question": "¿Qué novedad te atrae hoy y qué pequeño paso prudente puedes dar para explorarla?",
        "imagery": "Un viajero al borde del risco con una rosa blanca y un pequeño atado: símbolo del potencial aún no condicionado.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 1,
        "roman": "I",
        "name": "El Mago",
        "image_url": "/static/img/tarot/01.webp",
        "archetype": "Iniciativa y recursos disponibles",
        "astro_link": "Mercurio",
        "upright": "Ya cuentas sobre la mesa con las herramientas necesarias (mente, voluntad, afecto y acción) para dar forma a una idea.",
        "reversed": "Dispersión de energía, dudas sobre tu propia capacidad o intentos de forzar un resultado sin foco claro.",
        "extended_meaning": (
            "El Mago encarna el momento en que una idea deja de ser solo deseo y se convierte en oficio concreto. "
            "En la iconografía de Waite y Pamela Colman Smith, los cuatro palos del Tarot reposan frente a él "
            "para recordar que ya disponemos de pensamiento, emoción, impulso y recursos materiales en algún grado. "
            "En lo cotidiano, esta carta aparece cuando dejas de esperar una señal externa y decides dar el primer "
            "borrador, hacer la llamada pendiente o organizar tu mesa de trabajo. Su clave práctica es la intención "
            "enfocada: elegir una sola acción honesta y llevarla a tierra."
        ),
        "light_and_shadow": {
            "light": "Iniciativa lúcida, ingenio, concentración creativa y confianza en las propias herramientas.",
            "shadow": "Parálisis por perfeccionismo, dispersión en mil comienzos o promesas vacías para impresionar.",
        },
        "question": "¿Qué habilidad tuya está lista para ponerse en práctica hoy mismo?",
        "imagery": "Sobre la mesa descansan los cuatro palos (copa, espada, basto y oro) bajo el signo del infinito: foco consciente.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 2,
        "roman": "II",
        "name": "La Suma Sacerdotisa",
        "image_url": "/static/img/tarot/02.webp",
        "archetype": "Intuición y escucha silenciosa",
        "astro_link": "Luna",
        "upright": "Momento de observar más que de empujar. La respuesta madura en la pausa, los sueños y la percepción serena.",
        "reversed": "Desconexión de tu criterio interior por ruido externo, o información importante que aún no se ha puesto sobre la mesa.",
        "extended_meaning": (
            "Frente al dinamismo activo de El Mago, La Suma Sacerdotisa simboliza la inteligencia receptiva que "
            "escucha antes de hablar. Pollack la describe como la guardiana del umbral entre lo consciente y lo "
            "subterráneo: no fuerza respuestas, sino que deja que los matices decanten con el tiempo. En el día "
            "a día suele resonar cuando percibes algo sutil en una conversación o cuando una decisión compleja "
            "necesita dormir una noche en calma antes de responder. Honrar esta carta es respetar el valor del "
            "silencio y la observación paciente."
        ),
        "light_and_shadow": {
            "light": "Intuición serena, discreción, profundidad reflexiva y escucha atenta sin juicios rápidos.",
            "shadow": "Pasividad excesiva, ocultamiento innecesario o dudar de una percepción clara por inseguridad.",
        },
        "question": "¿Qué sabes ya en silencio, aunque todavía no lo hayas dicho en voz alta?",
        "imagery": "Sentada entre dos columnas (B y J, dualidad) frente a un velo de granadas: sabiduría receptiva.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 3,
        "roman": "III",
        "name": "La Emperatriz",
        "image_url": "/static/img/tarot/03.webp",
        "archetype": "Creatividad, cuidado y abundancia",
        "astro_link": "Venus",
        "upright": "Época fértil para nutrir proyectos, cuidar el cuerpo, disfrutar la belleza cotidiana y dejar crecer las cosas a su ritmo natural.",
        "reversed": "Cuidar demasiado a otros olvidándote de ti, o bloqueo creativo por exigencia excesiva.",
        "extended_meaning": (
            "La Emperatriz celebra la fecundidad de la vida entendida en sentido amplio: desde un proyecto creativo "
            "o un huerto doméstico hasta el modo cálido en que cuidamos el cuerpo y el entorno. Tanto Waite como "
            "Jodorowsky y Costa la asocian con el placer sano y la abundancia que florece cuando algo se riega con "
            "constancia y afecto. En la rutina diaria invita a bajar la prisa productivista para disfrutar una buena "
            "comida, un paseo atento o el proceso artesanal de crear sin juzgar el resultado antes de tiempo. Recuerda "
            "que nutrirte a ti mismo es la condición para poder acompañar bien a otros."
        ),
        "light_and_shadow": {
            "light": "Calidez, fertilidad creativa, disfrute sensorial, generosidad y respeto por los tiempos orgánicos.",
            "shadow": "Sobreprotección hacia los demás, descuido personal o frustración por exigir resultados inmediatos.",
        },
        "question": "¿Qué necesita hoy cuidado paciente en lugar de presión?",
        "imagery": "Rodeada de trigo maduro y agua corriente con el símbolo de Venus: fecundidad y arraigo sensorial.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 4,
        "roman": "IV",
        "name": "El Emperador",
        "image_url": "/static/img/tarot/04.webp",
        "archetype": "Estructura, criterio y límites",
        "astro_link": "Aries",
        "upright": "Estabilidad construida con orden, responsabilidad clara y decisiones firmes que protegen lo importante.",
        "reversed": "Rigidez excesiva, necesidad de controlarlo todo o falta de una estructura básica que te sostenga.",
        "extended_meaning": (
            "El Emperador simboliza el andamiaje que permite que un sueño no se desmorone al primer viento: "
            "horarios claros, presupuesto ordenado, palabra cumplida y límites respetuosos. En la lectura "
            "psicológica moderna no representa autoritarismo, sino la capacidad adulta de hacerse cargo de la "
            "propia vida y ofrecer un suelo firme. En lo cotidiano aparece cuando ordenas tus prioridades semanales, "
            "dices un «no» sereno para proteger tu descanso o asumes liderazgo responsable en un equipo. Su "
            "verdadera fuerza consiste en dar seguridad sin caer en la dureza."
        ),
        "light_and_shadow": {
            "light": "Estabilidad, criterio claro, responsabilidad madura y protección serena de lo valioso.",
            "shadow": "Inflexibilidad, control excesivo por miedo al caos o dificultad para delegar y mostrar ternura.",
        },
        "question": "¿Qué límite claro o rutina sencilla te daría más tranquilidad esta semana?",
        "imagery": "Trono de piedra esculpido con carneros: autoridad serena y organización duradera.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 5,
        "roman": "V",
        "name": "El Hierofante",
        "image_url": "/static/img/tarot/05.webp",
        "archetype": "Tradición, aprendizaje y valores",
        "astro_link": "Tauro",
        "upright": "Valor de estudiar con rigor, apoyarse en mentores confiables y honrar principios éticos compartidos.",
        "reversed": "Cuestionamiento sano de costumbres heredadas que ya no encajan con tu realidad actual.",
        "extended_meaning": (
            "El Hierofante representa la transmisión viva del saber: escuelas, oficios, libros clásicos, mentores "
            "y comunidades que conservan lo que generaciones anteriores aprendieron con esfuerzo. Pollack señala "
            "que esta carta nos invita a distinguir entre la tradición que nos sostiene y el dogma que nos encierra. "
            "En la vida diaria puede reflejar el deseo de formarte con seriedad, pedir consejo a alguien con "
            "experiencia o revisar qué valores éticos guían tus decisiones. Aprender con humildad y pensar con "
            "criterio propio no se oponen: se complementan."
        ),
        "light_and_shadow": {
            "light": "Respeto por el aprendizaje profundo, ética coherente, pertenencia sana y vocación de enseñar.",
            "shadow": "Conformismo acrítico, dogmatismo o rechazar todo consejo por rebeldía automática.",
        },
        "question": "¿De qué maestro, libro o comunidad te gustaría aprender con más profundidad?",
        "imagery": "Dos llaves cruzadas al pie del sitial: puente entre conocimiento transmitido y comprensión propia.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 6,
        "roman": "VI",
        "name": "Los Enamorados",
        "image_url": "/static/img/tarot/06.webp",
        "archetype": "Elección consciente y afinidad",
        "astro_link": "Géminis",
        "upright": "Armonía que nace de elegir desde tus valores auténticos — tanto en vínculos como en decisiones personales clave.",
        "reversed": "Indecisión prolongada, conflicto entre lo que deseas y lo que esperan otros, o necesidad de mayor coherencia.",
        "extended_meaning": (
            "Más allá del romance, tanto Waite (1910) como Jodorowsky y Costa destacan que Los Enamorados hablan "
            "ante todo de la libertad de elegir con el corazón despierto. Elegir con honestidad implica renunciar "
            "a la fantasía de tenerlo todo a la vez y comprometerse con aquello que de verdad resuena con tus "
            "valores. En la vida cotidiana aparece ante encrucijadas afectivas, vocacionales o éticas donde nadie "
            "puede decidir por ti. Cuando tu decisión nace de la coherencia interna, el vínculo contigo mismo y "
            "con los demás se vuelve más limpio y confiable."
        ),
        "light_and_shadow": {
            "light": "Afinidad genuina, reciprocidad afectiva, coherencia entre valores y decisiones valientes.",
            "shadow": "Duda crónica que posterga elegir, o complacer a otros traicionando el propio criterio.",
        },
        "question": "¿Qué elección hoy sería más fiel a quien quieres ser?",
        "imagery": "Dos figuras bajo un sol radiante: en la tradición de Waite simboliza tanto el vínculo como la encrucijada moral.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 7,
        "roman": "VII",
        "name": "El Carro",
        "image_url": "/static/img/tarot/07.webp",
        "archetype": "Dirección, impulso y autodominio",
        "astro_link": "Cáncer",
        "upright": "Avance decidido al coordinar fuerzas opuestas hacia una meta nítida. Confianza en tu capacidad de conducir el proceso.",
        "reversed": "Sensación de tirar en dos direcciones a la vez o apuro por acelerar sin haber fijado el rumbo.",
        "extended_meaning": (
            "El Carro ilustra el arte de avanzar sin negar las contradicciones internas: en la lámina de Pamela "
            "Colman Smith, dos esfinges de colores opuestos tiran del vehículo sin riendas físicas, mostrando que "
            "la dirección nace de la claridad mental y no de la violencia. En clave psicológica, señala etapas en "
            "las que conviene reunir disciplina, foco y confianza para atravesar un reto concreto. En lo cotidiano "
            "resuena cuando terminas un proyecto exigente, te mudas o sostienes una decisión a pesar de las dudas "
            "iniciales. El progreso duradero llega cuando tus impulsos y tu rumbo caminan hacia el mismo destino."
        ),
        "light_and_shadow": {
            "light": "Determinación clara, coordinación de recursos, valentía práctica y avance sostenido.",
            "shadow": "Aceleración sin brújula, terquedad competitiva o agotamiento por intentar forzar cada detalle.",
        },
        "question": "¿Cuál es la prioridad concreta que merece toda tu dirección esta semana?",
        "imagery": "Dos esfinges (blanca y negra) guiadas sin riendas físicas: dominio por claridad interior.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 8,
        "roman": "VIII",
        "name": "La Fuerza",
        "image_url": "/static/img/tarot/08.webp",
        "archetype": "Coraje sereno y templanza",
        "astro_link": "Leo",
        "upright": "Firmeza amable: integrar impulsos intensos mediante paciencia, compasión y presencia tranquila, nunca por fuerza bruta.",
        "reversed": "Agotamiento emocional, duda de ti mismo o impaciencia frente a un proceso que pide suavidad.",
        "extended_meaning": (
            "La Fuerza redefine qué significa ser fuerte: lejos de la dureza o el choque, muestra a una persona "
            "serena dialogando con un león a través de la calma y el respeto. Rachel Pollack interpreta al león "
            "como nuestras emociones más intensas —enojo, deseo, miedo o pasión—, que no necesitan ser reprimidas "
            "ni desbordadas, sino acompañadas con presencia. En la vida diaria aparece cuando sostienes una "
            "conversación difícil sin levantar la voz o te tratas con paciencia mientras superas un hábito costoso. "
            "La verdadera valentía combina firmeza de límites con ternura hacia lo humano."
        ),
        "light_and_shadow": {
            "light": "Coraje tranquilo, autorregulación emocional, compasión firme y resiliencia cotidiana.",
            "shadow": "Reprimir el cansancio hasta estallar, autocrítica dura o confundir suavidad con debilidad.",
        },
        "question": "¿Dónde puedes responder con firmeza tranquila en lugar de dureza o retirada?",
        "imagery": "Una figura serena acaricia suavemente las fauces de un león bajo el símbolo del infinito.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 9,
        "roman": "IX",
        "name": "El Ermitaño",
        "image_url": "/static/img/tarot/09.webp",
        "archetype": "Introspección y farol propio",
        "astro_link": "Virgo",
        "upright": "Pausa voluntaria para pensar sin prisa, filtrar opiniones ajenas y encontrar una verdad sobria y propia.",
        "reversed": "Aislamiento prolongado que se vuelve soledad, o resistencia a tomar un descanso reflexivo necesario.",
        "extended_meaning": (
            "El Ermitaño no huye del mundo por tristeza: se retira un momento para volver a escuchar su propio "
            "criterio en medio del ruido diario. Su farol no ilumina todo el horizonte, sino apenas los próximos "
            "pasos, recordándonos que no hace falta tener resueltos los próximos cinco años para caminar hoy con "
            "honestidad. En la vida cotidiana invita a escribir un diario, dar una caminata sin auriculares o "
            "revisar una decisión importante lejos de la presión social. Esa pausa elegida devuelve sobriedad, "
            "independencia y una calma que luego enriquece también los vínculos."
        ),
        "light_and_shadow": {
            "light": "Lucidez serena, autonomía de pensamiento, madurez reflexiva y disfrute de la soledad fértil.",
            "shadow": "Aislamiento defensivo, frialdad emocional o rumiar en círculos sin compartir lo que preocupa.",
        },
        "question": "¿Qué claridad aparecería si te regalaras una hora sin pantallas ni interrupciones?",
        "imagery": "Sostiene una linterna que ilumina solo los próximos pasos: suficiente para caminar con lucidez.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 10,
        "roman": "X",
        "name": "La Rueda de la Fortuna",
        "image_url": "/static/img/tarot/10.webp",
        "archetype": "Ciclos y cambio de etapa",
        "astro_link": "Júpiter",
        "upright": "Giro de ciclo y movimiento externo: reconocer qué cambia alrededor y mantener el centro estable mientras la rueda gira.",
        "reversed": "Resistencia a un cambio inevitable o repetición de un hábito antiguo que pide una respuesta distinta.",
        "extended_meaning": (
            "La Rueda de la Fortuna simboliza el carácter cíclico de la existencia: etapas de expansión y de "
            "recogimiento, circunstancias que no controlamos y oportunidades que surgen cuando menos lo planeamos. "
            "Jodorowsky y Costa señalan que el secreto de la rueda está en su eje inmóvil: cuanto más cerca te "
            "mantienes de tus valores esenciales, menos te marea el vaivén externo. En lo cotidiano recuerda que "
            "ni una racha difícil ni un pico de éxito son definitivos, y que detectar patrones repetidos nos permite "
            "responder con mayor libertad. Acompañar el movimiento con flexibilidad transforma la sorpresa en aprendizaje."
        ),
        "light_and_shadow": {
            "light": "Adaptabilidad, sentido del momento oportuno, humildad ante los ciclos y apertura al cambio.",
            "shadow": "Sensación de impotencia fatalista, apego a cómo eran antes las cosas o repetir la misma inercia.",
        },
        "question": "¿Qué etapa está cambiando a tu alrededor y cómo puedes acompañarla con flexibilidad?",
        "imagery": "Rueda con letras TARO/ROTA rodeada por los cuatro signos fijos: permanencia en medio del cambio.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 11,
        "roman": "XI",
        "name": "La Justicia",
        "image_url": "/static/img/tarot/11.webp",
        "archetype": "Equilibrio, verdad y causa–efecto",
        "astro_link": "Libra",
        "upright": "Claridad objetiva, acuerdos justos y responsabilidad honesta por las consecuencias de tus decisiones.",
        "reversed": "Desbalance entre lo que das y recibes, o postergación de una conversación franca y necesaria.",
        "extended_meaning": (
            "La Justicia mira de frente con una balanza en una mano y una espada recta en la otra: simboliza la "
            "honestidad sin autoengaño y el vínculo directo entre nuestras elecciones y sus consecuencias. En la "
            "lectura psicológica de Pollack no habla de castigo, sino de equilibrio lúcido y de asumir la propia "
            "parte en cada situación. En la vida práctica invita a leer la letra pequeña, revisar si un acuerdo "
            "laboral o afectivo es verdaderamente recíproco y hablar con transparencia sin culpa ni reproche. "
            "Elegir lo justo devuelve paz mental porque alinea lo que piensas, dices y haces."
        ),
        "light_and_shadow": {
            "light": "Integridad, imparcialidad, acuerdos transparentes y responsabilidad serena ante los hechos.",
            "shadow": "Rigidez moralista, autojuicio implacable o evitar reconocer un desequilibrio evidente.",
        },
        "question": "¿Qué decisión sería la más justa tanto para los demás como para ti?",
        "imagery": "Balanza y espada recta en equilibrio simétrico: discernimiento imparcial.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 12,
        "roman": "XII",
        "name": "El Colgado",
        "image_url": "/static/img/tarot/12.webp",
        "archetype": "Cambio de perspectiva y pausa fértil",
        "astro_link": "Neptuno / Agua",
        "upright": "Detenerse a mirar una situación desde otro ángulo revela soluciones invisibles cuando intentabas forzarla.",
        "reversed": "Estancamiento innecesario o esperar a que todo se resuelva solo cuando ya viste la lección.",
        "extended_meaning": (
            "A primera vista parece una postura incómoda, pero el rostro tranquilo y el halo luminoso del personaje "
            "revelan que se trata de una suspensión voluntaria para ver el mundo del revés. En el simbolismo "
            "moderno del Tarot, El Colgado aparece cuando empujar más fuerte ya no sirve y el verdadero avance "
            "consiste en cambiar de marco mental. En lo cotidiano ocurre cuando dejas de insistir en la misma "
            "estrategia laboral o en una discusión en bucle y pruebas escuchar el problema desde el punto de vista "
            "contrario. A veces soltar el apuro durante unos días ahorra meses de esfuerzo en la dirección equivocada."
        ),
        "light_and_shadow": {
            "light": "Lucidez lateral, humildad para replantear supuestos, paciencia creativa y desapego sano.",
            "shadow": "Victimismo pasivo, indecisión eterna o sacrificar necesidades propias esperando reconocimiento.",
        },
        "question": "¿Cómo se vería este mismo problema si lo miraras desde el punto de vista opuesto?",
        "imagery": "Suspendido serenamente con un halo luminoso alrededor de la cabeza: comprensión a través de la pausa.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 13,
        "roman": "XIII",
        "name": "La Muerte",
        "image_url": "/static/img/tarot/13.webp",
        "archetype": "Cierre de ciclo y renovación",
        "astro_link": "Escorpio",
        "upright": "Fin natural de una etapa, hábito o identidad que ya dio su fruto, abriendo espacio limpio para lo nuevo (nunca literal).",
        "reversed": "Aferrarse por costumbre a algo que ya terminó, alargando el desgaste de la transición.",
        "extended_meaning": (
            "Pocas cartas han sido tan malentendidas por el sensacionalismo como el Arcano XIII: tanto Waite como "
            "Pollack y Jodorowsky subrayan que su sentido es siempre simbólico y regenerativo, nunca literal ni "
            "fatalista. Representa la poda necesaria para que una planta vuelva a brotar, el final de una etapa "
            "profesional, de una creencia infantil o de un hábito que ya cumplió su función. Al fondo de la lámina "
            "de Rider-Waite el sol ya está saliendo entre dos torres, recordando que todo cierre honesto trae aire "
            "fresco. Despedir con gratitud lo que terminó te libera energía para habitar el presente."
        ),
        "light_and_shadow": {
            "light": "Renovación profunda, capacidad de cerrar capítulos con honestidad y desprendimiento liberador.",
            "shadow": "Miedo al cambio que prolonga situaciones agotadas, o cortes bruscos sin elaborar el duelo.",
        },
        "question": "¿Qué necesitas despedir con gratitud para que algo nuevo pueda respirar?",
        "imagery": "En el horizonte ya asoma el sol naciente entre dos torres: todo final prepara un amanecer.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 14,
        "roman": "XIV",
        "name": "La Templanza",
        "image_url": "/static/img/tarot/14.webp",
        "archetype": "Alquimia, mesura y síntesis",
        "astro_link": "Sagitario",
        "upright": "Integración paciente de elementos distintos en la proporción justa. Ritmo sano, moderación y recuperación de armonía.",
        "reversed": "Excesos, impaciencia o sensación de ir de un extremo al otro sin encontrar el punto medio.",
        "extended_meaning": (
            "La Templanza muestra la paciencia artesanal de mezclar dos líquidos en movimiento sin derramar una "
            "gota: simboliza el arte cotidiano de dosificar energías opuestas. No propone tibieza, sino proporción "
            "inteligente entre trabajo y descanso, razón y afecto, ambición y calma. En el día a día suele aparecer "
            "después de temporadas intensas, invitando a recuperar un ritmo respirable y a reparar pequeños "
            "desequilibrios antes de que crezcan. Su lección silenciosa es que la serenidad se construye con "
            "gestos moderados y sostenibles."
        ),
        "light_and_shadow": {
            "light": "Equilibrio dinámico, paciencia curativa, diplomacia interior y sentido de la proporción.",
            "shadow": "Oscilar entre extremos, prisa por resultados inmediatos o evitar involucrarse por miedo al desorden.",
        },
        "question": "¿Qué dos aspectos de tu vida necesitan combinarse hoy con más mesura?",
        "imagery": "Un pie en tierra y otro en el agua, trasvasando líquido entre dos copas: equilibrio dinámico.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 15,
        "roman": "XV",
        "name": "El Diablo",
        "image_url": "/static/img/tarot/15.webp",
        "archetype": "Apegos, sombra y lucidez sobre ataduras",
        "astro_link": "Capricornio",
        "upright": "Invita a mirar con humor y honestidad los hábitos, miedos o dependencias que parecen atarte (las cadenas suelen estar flojas).",
        "reversed": "Momento de despertar y soltar un condicionamiento, una relación desigual o una rutina que te restaba libertad.",
        "extended_meaning": (
            "En la lámina de Pamela Colman Smith hay un detalle revelador: las cadenas alrededor de los cuellos "
            "son tan anchas que las figuras podrían quitárselas por sí mismas en cualquier momento. Por eso Pollack "
            "y Jodorowsky leen El Diablo como un espejo lúcido de nuestros apegos, automatismos, miedos a la "
            "escasez o deseos que no nos atrevemos a reconocer abiertamente. En lo cotidiano aparece cuando notas "
            "que sigues en un hábito compulsivo, en una queja repetida o en una obligación que en realidad nadie "
            "te impone. Mirar la propia sombra sin culpa —e incluso con sentido del humor— es el primer paso para "
            "recuperar libertad."
        ),
        "light_and_shadow": {
            "light": "Lucidez frente a autoengaños, reconocimiento sano del deseo, vitalidad y poder de emancipación.",
            "shadow": "Apegos compulsivos, cinismo, culpa paralizante o ceder la propia autonomía por comodidad.",
        },
        "question": "¿Qué 'obligación' que sientes hoy es en realidad una atadura que podrías aflojar?",
        "imagery": "En Rider-Waite las cadenas alrededor de los cuellos son amplias y podrían retirarse voluntariamente.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 16,
        "roman": "XVI",
        "name": "La Torre",
        "image_url": "/static/img/tarot/16.webp",
        "archetype": "Verdad súbita y liberación de lo frágil",
        "astro_link": "Marte",
        "upright": "Caída de una suposición falsa o estructura demasiado estrecha: aunque sacude, despeja el terreno para construir sobre roca.",
        "reversed": "Postergar un cambio evidente por miedo al sacudón, o procesar internamente una revelación importante.",
        "extended_meaning": (
            "La Torre asusta a primera vista, pero en la tradición psicológica de Pollack y en Jodorowsky y Costa "
            "no representa una catástrofe arbitraria, sino el derrumbe liberador de una fachada que ya nos quedaba "
            "pequeña. El rayo simboliza una toma de conciencia repentina: ver de pronto que un plan, un rol o una "
            "expectativa ya no se sostienen en la realidad. En la vida diaria puede vivirse como una conversación "
            "franca que despeja años de malentendidos o un giro imprevisto que te obliga a simplificar. Cuando cae "
            "lo artificial, queda espacio limpio y verdadero para reconstruir con cimientos más honestos."
        ),
        "light_and_shadow": {
            "light": "Revelación liberadora, autenticidad sin máscaras, valentía para soltar estructuras obsoletas.",
            "shadow": "Pánico al cambio, aferrarse a apariencias rígidas o provocar rupturas impulsivas sin cuidado.",
        },
        "question": "¿Qué idea o plan rígido ya no se sostiene y te aliviaría reconstruir de forma más honesta?",
        "imagery": "Un relámpago corona la torre: símbolo de revelación repentina que derrumba lo artificial.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 17,
        "roman": "XVII",
        "name": "La Estrella",
        "image_url": "/static/img/tarot/17.webp",
        "archetype": "Esperanza serena y orientación",
        "astro_link": "Acuario",
        "upright": "Calma después de la tormenta, renovación de la confianza, inspiración auténtica y sentido de propósito limpio.",
        "reversed": "Cansancio que nubla el ánimo: recordatorio de volver a lo sencillo que reaviva tu ilusión.",
        "extended_meaning": (
            "Justo después de La Torre llega La Estrella como un cielo despejado al anochecer: no promete "
            "milagros instantáneos, sino una confianza serena y un norte claro que guía el camino. La figura "
            "vierte agua sobre el estanque y sobre la tierra, recordando que nuestra sensibilidad necesita nutrir "
            "tanto el mundo interior como gestos concretos en la realidad. En el día a día señala alivio tras una "
            "etapa exigente, inspiración artística o la certeza tranquila de estar avanzando hacia algo valioso. "
            "Cuidar la esperanza realista es una forma silenciosa de sabiduría."
        ),
        "light_and_shadow": {
            "light": "Esperanza lúcida, serenidad, inspiración creativa, generosidad y sentido claro de orientación.",
            "shadow": "Desánimo pasajero por fatiga, desconexión de los propios ideales o idealización poco práctica.",
        },
        "question": "¿Qué horizonte luminoso te recuerda para qué haces lo que haces?",
        "imagery": "Una estrella central y siete menores sobre aguas calmas: claridad y guía interior.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 18,
        "roman": "XVIII",
        "name": "La Luna",
        "image_url": "/static/img/tarot/18.webp",
        "archetype": "Imaginación, incertidumbre y profundidad",
        "astro_link": "Piscis",
        "upright": "Tramo donde no todo está iluminado aún: excelente para la creatividad y los sueños, pero pide no sacar conclusiones precipitadas por miedo.",
        "reversed": "La niebla empieza a despejarse; las sospechas o confusiones se aclaran con hechos concretos.",
        "extended_meaning": (
            "Bajo la luz lunar las siluetas se alargan y es fácil confundir una sombra con una amenaza real: así "
            "retrata este arcano los momentos de incertidumbre, sensibilidad onírica e imaginación muy despierta. "
            "Pollack destaca su doble tesoro: por un lado abre puertas fértiles al arte, la memoria y los sueños; "
            "por otro nos enseña a no dar por ciertas nuestras suposiciones ansiosas hasta comprobar los hechos "
            "a la luz del día. En lo cotidiano aparece cuando te falta información para decidir o cuando una emoción "
            "antigua tiñe una situación presente. Caminar despacio por el sendero sin correr ni paralizarse es su "
            "mejor medicina."
        ),
        "light_and_shadow": {
            "light": "Imaginación rica, sensibilidad poética, escucha de los sueños y valentía para tolerar lo incierto.",
            "shadow": "Proyecciones ansiosas, malentendidos por suponer en vez de preguntar o confusión emocional.",
        },
        "question": "¿Qué parte de tu inquietud actual es un hecho real y qué parte es imaginación anticipada?",
        "imagery": "Sendero entre dos torres bajo luz lunar: aprender a caminar con calma aunque el mapa no esté completo.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 19,
        "roman": "XIX",
        "name": "El Sol",
        "image_url": "/static/img/tarot/19.webp",
        "archetype": "Claridad, vitalidad y alegría simple",
        "astro_link": "Sol",
        "upright": "Época de transparencia, energía renovada, disfrute genuino y confianza en mostrarte tal cual eres.",
        "reversed": "Alegría disponible pero temporalmente opacada por cansancio o autocrítica; vuelve a celebrar avances pequeños.",
        "extended_meaning": (
            "Tras la penumbra de La Luna, El Sol trae luz franca y calor sin dobleces: todo se ve con nitidez y "
            "la alegría recupera su sencillez. En la iconografía de Waite y Colman Smith, los girasoles abiertos "
            "y el niño libre evocan la vitalidad que aparece cuando dejamos de complicar en exceso lo que ya es "
            "bueno. En la vida cotidiana invita a agradecer en voz alta, compartir un logro con personas queridas "
            "y recuperar actividades que te devuelven entusiasmo genuino. Permitirse disfrutar sin culpa fortalece "
            "también la generosidad hacia quienes te rodean."
        ),
        "light_and_shadow": {
            "light": "Claridad mental, vitalidad cálida, gratitud espontánea, transparencia y disfrute sincero.",
            "shadow": "Exceso de protagonismo, cansancio por querer brillar siempre o minimizar logros reales.",
        },
        "question": "¿Qué motivo concreto de gratitud o alegría merece celebrarse hoy?",
        "imagery": "Girasoles abiertos bajo un sol franco: sencillez, calor y verdad sin dobleces.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 20,
        "roman": "XX",
        "name": "El Juicio",
        "image_url": "/static/img/tarot/20.webp",
        "archetype": "Despertar, balance y llamado interior",
        "astro_link": "Plutón",
        "upright": "Momento de recapitulación lúcida: perdonar errores pasados, reconocer cuánto creciste y responder a una vocación más madura.",
        "reversed": "Autocrítica severa que impide pasar página o postergar una decisión que ya sientes clara.",
        "extended_meaning": (
            "El Juicio no trata de condenar el pasado, sino de despertar a una versión más consciente y libre de "
            "uno mismo. Tanto Rachel Pollack como Jodorowsky y Costa lo leen como el instante en que oyes una "
            "llamada interior clara: comprendes el hilo que unía experiencias antiguas y sientes que ya puedes "
            "responder con mayor madurez. En lo cotidiano resuena al hacer un balance honesto del año, perdonarte "
            "tropiezos antiguos o animarte por fin a seguir una vocación largamente postergada. Evaluar con "
            "compasión convierte la memoria en impulso hacia adelante."
        ),
        "light_and_shadow": {
            "light": "Lucidez biográfica, perdón liberador, renovación vocacional y respuesta consciente a lo importante.",
            "shadow": "Autocrítica implacable, rumiar errores antiguos o ignorar un llamado de cambio ya evidente.",
        },
        "question": "Si miraras el último año con compasión y honestidad, ¿qué aprendizaje central destacarías?",
        "imagery": "Figuras que se elevan al oír una llamada clara: renovación de propósito.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
    {
        "number": 21,
        "roman": "XXI",
        "name": "El Mundo",
        "image_url": "/static/img/tarot/21.webp",
        "archetype": "Plenitud, cierre logrado e integración",
        "astro_link": "Saturno",
        "upright": "Culminación armónica de un ciclo: integrar lo aprendido, honrar tus logros y prepararte para una escala nueva.",
        "reversed": "Un ciclo casi completo al que le falta un último cierre concreto o un gesto de reconocimiento.",
        "extended_meaning": (
            "El Mundo cierra la serie de los 22 Arcanos Mayores celebrando la integración: cuerpo, mente, afecto "
            "y propósito bailan en armonía dentro de la corona de laurel. No significa perfección inmóvil, sino "
            "el sentimiento genuino de haber completado una etapa importante y haber hecho propio lo aprendido en "
            "el camino. En la vida cotidiana aparece al terminar una formación, cerrar una obra compleja o sentir "
            "que por fin habitas tu lugar en el mundo con serenidad. Honrar el final de un ciclo es la mejor "
            "plataforma para volver al cero de El Loco en una espiral más madura."
        ),
        "light_and_shadow": {
            "light": "Sensación de plenitud, cierre logrado, gratitud por el recorrido e integración madura.",
            "shadow": "Dejar proyectos al noventa por ciento por miedo a cerrarlos, o pasar de largo sin celebrar lo conseguido.",
        },
        "question": "¿Qué proyecto o etapa merece un cierre consciente antes de abrir el siguiente capítulo?",
        "imagery": "Corona de laurel rodeada por los cuatro elementos en equilibrio: totalidad alcanzada.",
        "sources": list(_TAROT_CARD_SOURCES),
    },
]

SPREAD_POSITIONS: dict[int, list[str]] = {
    1: ["Espejo del día"],
    3: ["Situación actual", "Desafío o aprendizaje", "Consejo reflexivo"],
}


def _enrich_card_artwork(card: dict) -> dict:
    image_url, artwork_source = resolve_card_artwork(card["number"])
    return {
        **card,
        "image_url": image_url,
        "artwork_source": artwork_source,
    }


for _arc in MAJOR_ARCANA:
    _img_url, _art_src = resolve_card_artwork(_arc["number"])
    _arc["image_url"] = _img_url
    _arc["artwork_source"] = _art_src


def list_all_major_arcana() -> list[dict]:
    """Return the complete gallery of all 22 Major Arcana with resolved artwork and bibliographic sources."""
    return [
        {
            **_enrich_card_artwork(card),
            "source_details": resolve_sources(card["sources"]),
        }
        for card in MAJOR_ARCANA
    ]


def draw_tarot(count: int = 3, allow_reversed: bool = True) -> dict:
    """Draw 1 or 3 Major Arcana cards in Spanish with reflective prompts, resolved artwork, and sources."""
    safe_count = max(1, min(int(count), 5))
    chosen = random.sample(MAJOR_ARCANA, safe_count)
    labels = SPREAD_POSITIONS.get(safe_count, [f"Carta {i + 1}" for i in range(safe_count)])

    cards_out = []
    for idx, card in enumerate(chosen):
        is_reversed = allow_reversed and (random.random() < 0.35)
        image_url, artwork_source = resolve_card_artwork(card["number"])
        cards_out.append(
            {
                "position": labels[idx],
                "number": card["number"],
                "roman": card["roman"],
                "name": card["name"],
                "image_url": image_url,
                "artwork_source": artwork_source,
                "orientation": "Invertida" if is_reversed else "Al derecho",
                "is_reversed": is_reversed,
                "archetype": card["archetype"],
                "astro_link": card["astro_link"],
                "reading": card["reversed"] if is_reversed else card["upright"],
                "extended_meaning": card["extended_meaning"],
                "light_and_shadow": card["light_and_shadow"],
                "question": card["question"],
                "imagery": card["imagery"],
                "sources": card["sources"],
                "source_details": resolve_sources(card["sources"]),
            }
        )

    return {
        "deck": "Arcanos Mayores (Tradición Rider-Waite-Smith)",
        "approach_note": (
            "El Tarot se presenta aquí como una herramienta simbólica de reflexión personal — no como "
            "adivinación fatalista — basada en la iconografía clásica de A. E. Waite y Pamela Colman Smith "
            "(1910) y la lectura psicológica de Rachel Pollack (1980) y Alejandro Jodorowsky & Marianne Costa (2004)."
        ),
        "cards": cards_out,
        "sources": resolve_sources(["WAI-1910", "POL-1980", "JOD-2004", "EPIST-FORER"]),
    }


# ---------------------------------------------------------------------------
# Conexión Personal: Arcanos Natales, Año Personal y Tirada vinculada a la Carta
# ---------------------------------------------------------------------------

SIGN_TO_ARCANA: dict[str, int] = {
    "Aries": 4,
    "Tauro": 5,
    "Géminis": 6,
    "Cáncer": 7,
    "Leo": 8,
    "Virgo": 9,
    "Libra": 11,
    "Escorpio": 13,
    "Sagitario": 14,
    "Capricornio": 15,
    "Acuario": 17,
    "Piscis": 18,
}

PLANET_TO_ARCANA: dict[str, int] = {
    "Urano": 0,
    "Mercurio": 1,
    "Luna": 2,
    "Venus": 3,
    "Júpiter": 10,
    "Neptuno": 12,
    "Marte": 16,
    "Sol": 19,
    "Plutón": 20,
    "Saturno": 21,
}

ARCANA_ELEMENT: dict[int, str] = {
    0: "Aire",
    1: "Aire",
    2: "Agua",
    3: "Tierra",
    4: "Fuego",
    5: "Tierra",
    6: "Aire",
    7: "Agua",
    8: "Fuego",
    9: "Tierra",
    10: "Fuego",
    11: "Aire",
    12: "Agua",
    13: "Agua",
    14: "Fuego",
    15: "Tierra",
    16: "Fuego",
    17: "Aire",
    18: "Agua",
    19: "Fuego",
    20: "Agua",
    21: "Tierra",
}


def _get_arcana_by_number(number: int) -> dict:
    idx = int(number) % 22
    card = MAJOR_ARCANA[idx]
    return {
        **_enrich_card_artwork(card),
        "element": ARCANA_ELEMENT.get(idx, "Aire"),
        "source_details": resolve_sources(card["sources"]),
    }


def _reduce_date_to_arcana(day: int, month: int, year: int) -> tuple[int, str]:
    """Theosophical reduction DD + MM + YYYY -> 0..21 (22 maps to 0 El Loco), returning (arcana_num, formula)."""
    total = day + month + year
    steps = [f"{day:02d} + {month:02d} + {year} = {total}"]
    current = total
    while current > 22:
        digits = [int(ch) for ch in str(current)]
        nxt = sum(digits)
        steps.append(f"{'+'.join(str(d) for d in digits)} = {nxt}")
        current = nxt
    arc_num = 0 if current == 22 else current
    if current == 22:
        steps.append("22 → 0 (El Loco)")
    return arc_num, " → ".join(steps)


def build_personal_tarot_profile(
    date_str: str,
    natal_chart: dict | None = None,
    name: str = "",
    reference_year: int | None = None,
) -> dict:
    """Compute a user's personal Tarot archetypes from birth date and natal chart (Big Three)."""
    from datetime import datetime, timezone

    parts = [int(p) for p in date_str.strip().split("-")]
    year, month, day = parts[0], parts[1], parts[2]
    cur_year = reference_year or datetime.now(timezone.utc).year

    birth_num, birth_formula = _reduce_date_to_arcana(day, month, year)
    year_num, year_formula = _reduce_date_to_arcana(day, month, cur_year)

    birth_card = _get_arcana_by_number(birth_num)
    year_card = _get_arcana_by_number(year_num)

    big_three_cards: list[dict] = []
    if natal_chart:
        planets = natal_chart.get("planets", [])
        sun_p = next((p for p in planets if p.get("name") == "Sol"), None)
        moon_p = next((p for p in planets if p.get("name") == "Luna"), None)
        asc = (natal_chart.get("angles") or {}).get("ascendant")

        if sun_p and sun_p.get("sign") in SIGN_TO_ARCANA:
            big_three_cards.append(
                {
                    "role": f"Arcano de tu Sol ({sun_p['sign']})",
                    "basis": f"Tu Sol natal en {sun_p['formatted']} enlaza en la correspondencia clásica Waite-Smith con este arquetipo.",
                    "card": _get_arcana_by_number(SIGN_TO_ARCANA[sun_p["sign"]]),
                }
            )
        if moon_p and moon_p.get("sign") in SIGN_TO_ARCANA:
            big_three_cards.append(
                {
                    "role": f"Arcano de tu Luna ({moon_p['sign']})",
                    "basis": f"Tu Luna natal en {moon_p['formatted']} resuena simbólicamente con este arcano para tu mundo emocional.",
                    "card": _get_arcana_by_number(SIGN_TO_ARCANA[moon_p["sign"]]),
                }
            )
        if asc and asc.get("sign") in SIGN_TO_ARCANA:
            big_three_cards.append(
                {
                    "role": f"Arcano de tu Ascendente ({asc['sign']})",
                    "basis": f"Tu Ascendente en {asc['formatted']} refleja cómo entras en escena a través de esta imagen simbólica.",
                    "card": _get_arcana_by_number(SIGN_TO_ARCANA[asc["sign"]]),
                }
            )

    clean_name = name.strip()
    return {
        "person_name": clean_name or None,
        "birth_date": date_str,
        "current_year": cur_year,
        "birth_arcana": {
            "role": "Arcano de Nacimiento",
            "formula": birth_formula,
            "explanation": (
                "Calculado mediante reducción simbólica de tu fecha de nacimiento (método clásico "
                "popularizado por Mary K. Greer, Rachel Pollack y Jodorowsky & Costa): señala un hilo "
                "temático recurrente de aprendizaje a lo largo de la vida."
            ),
            "card": birth_card,
        },
        "year_arcana": {
            "role": f"Arcano del Año Personal ({cur_year})",
            "formula": year_formula,
            "explanation": (
                f"Combina tu día y mes de nacimiento con el año en curso ({cur_year}) para ofrecer "
                "una lente reflexiva simbólica sobre el ciclo que transitas este año."
            ),
            "card": year_card,
        },
        "big_three_arcana": big_three_cards,
        "transparency_note": (
            "Las correspondencias entre signos y Arcanos Mayores proceden de la tradición simbólica "
            "Rider-Waite-Smith (1910), mientras que los Arcanos de Nacimiento y Año Personal son "
            "herramientas numerológico-simbólicas de reflexión (Pollack, Jodorowsky). No determinan tu destino."
        ),
        "sources": resolve_sources(["WAI-1910", "POL-1980", "JOD-2004", "EPIST-FORER"]),
    }


def draw_personal_tarot(
    count: int = 3,
    allow_reversed: bool = True,
    natal_chart: dict | None = None,
    transits_data: dict | None = None,
    person_name: str = "",
    birth_date: str | None = None,
    intention: str = "",
) -> dict:
    """Draw a genuine random spread and cross-reference each card with the user's natal chart and today's transits."""
    base = draw_tarot(count=count, allow_reversed=allow_reversed)
    clean_name = person_name.strip()
    clean_intention = intention.strip()

    personal_profile = None
    if birth_date:
        personal_profile = build_personal_tarot_profile(
            date_str=birth_date,
            natal_chart=natal_chart,
            name=clean_name,
        )

    # Collect user's personal resonance indices
    birth_num = personal_profile["birth_arcana"]["card"]["number"] if personal_profile else None
    year_num = personal_profile["year_arcana"]["card"]["number"] if personal_profile else None
    big_three_map: dict[int, str] = {}
    if personal_profile:
        for item in personal_profile["big_three_arcana"]:
            big_three_map[item["card"]["number"]] = item["role"]

    dominant_el = None
    least_el = None
    sun_sign = None
    moon_sign = None
    if natal_chart:
        bal = natal_chart.get("balance") or {}
        dominant_el = bal.get("dominant_element")
        least_el = bal.get("least_element")
        planets = natal_chart.get("planets") or []
        sun_p = next((p for p in planets if p.get("name") == "Sol"), None)
        moon_p = next((p for p in planets if p.get("name") == "Luna"), None)
        sun_sign = sun_p["sign"] if sun_p else None
        moon_sign = moon_p["sign"] if moon_p else None

    active_transits = (transits_data or {}).get("transits") or []

    enriched_cards = []
    for card in base["cards"]:
        num = card["number"]
        card_el = ARCANA_ELEMENT.get(num, "Aire")
        connections: list[str] = []
        badges: list[str] = []

        if birth_num is not None and num == birth_num:
            badges.append("★ Coincide con tu Arcano de Nacimiento")
            connections.append(
                "Esta carta es tu propio Arcano de Nacimiento: hoy te devuelve al tema central de tu recorrido vital."
            )
        if year_num is not None and num == year_num:
            badges.append("★ Coincide con tu Arcano del Año")
            connections.append(
                "Coincide con tu Arcano del Año Personal: subraya el aprendizaje principal de esta etapa anual."
            )
        if num in big_three_map:
            badges.append(f"☉ {big_three_map[num]}")
            connections.append(
                f"Resuena directamente con {big_three_map[num].lower()} en tu carta natal."
            )

        # Check active transits matching card's astro_link planet
        for tr in active_transits[:6]:
            if tr.get("planet_a") and tr["planet_a"] in card["astro_link"]:
                badges.append(f"Tránsito activo: {tr['planet_a']}")
                connections.append(
                    f"Hoy {tr['planet_a']} forma un tránsito exacto ({tr['aspect'].lower()} a tu {tr['planet_b']} natal, orbe {tr['orb']}°): "
                    "la carta ofrece un espejo simbólico para ese mismo movimiento celeste."
                )
                break

        # Element balance resonance
        if least_el and card_el == least_el:
            connections.append(
                f"Aporta cualidad de {card_el}, justo el elemento con menor peso en tu carta natal: "
                "te invita a practicar una energía que normalmente no es tu primera reacción automática."
            )
        elif dominant_el and card_el == dominant_el:
            connections.append(
                f"Refuerza tu elemento dominante ({card_el}): te habla en un lenguaje que ya conoces bien "
                "y te pide usarlo con conciencia."
            )

        if not connections and natal_chart:
            connections.append(
                f"Vínculo simbólico {card['astro_link']} ({card_el}): observa cómo dialoga con tu Sol en {sun_sign or 'tu carta'} "
                f"y tu Luna en {moon_sign or 'tu carta'}."
            )

        enriched_cards.append(
            {
                **card,
                "element": card_el,
                "personal_badges": badges,
                "personal_connections": connections,
            }
        )

    greeting = (
        f"Tirada reflexiva conectada a la carta de {clean_name}"
        if clean_name
        else "Tirada reflexiva conectada a tu carta natal"
    )
    if not natal_chart and not birth_date:
        greeting = "Tirada reflexiva general (calcula tu carta para personalizar los vínculos)"

    return {
        **base,
        "personalized": bool(natal_chart or birth_date),
        "greeting": greeting,
        "intention": clean_intention or None,
        "personal_profile": personal_profile,
        "cards": enriched_cards,
        "methodology_note": (
            "El sorteo de cartas es 100% aleatorio (no alteramos el azar): la personalización cruza "
            "las cartas que salen con tu Arcano de Nacimiento, tu Año Personal, el balance de elementos "
            "de tu carta natal y tus tránsitos activos hoy."
        ),
    }

