"""Base de conocimiento astrológico en español claro para personas no especialistas.

Cada entrada distingue con transparencia entre:
- Lo que ocurre astronómicamente (efemérides verificables).
- Lo que propone la tradición interpretativa, citando sus fuentes primarias.
- Preguntas reflexivas prácticas (enfoque humanista no determinista).
"""

from __future__ import annotations

from src.core.sources import resolve_sources

SIGNS: list[dict] = [
    {
        "index": 0,
        "id": "aries",
        "name": "Aries",
        "glyph": "♈\uFE0E",
        "element": "Fuego",
        "modality": "Cardinal",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Marte",
        "modern_ruler": "Marte",
        "season_note": "Comienza en el equinoccio de marzo (inicio de la primavera en el hemisferio norte).",
        "keywords": ["Iniciativa", "Coraje", "Impulso", "Franqueza"],
        "summary": "Energía de arranque, acción directa y voluntad de abrir camino sin pedir permiso.",
        "sun_meaning": (
            "Tu identidad vital se energiza cuando lideras, inicias proyectos nuevos o defiendes "
            "causas con claridad directa. Aprendes actuando antes que sobreanalizando."
        ),
        "moon_meaning": (
            "Tus emociones reaccionan con rapidez, franqueza y calor. Necesitas espacio para actuar "
            "con autonomía y canalizar la frustración en movimiento o decisiones concretas."
        ),
        "asc_meaning": (
            "Proyectas vitalidad, decisión y espontaneidad al llegar a un lugar nuevo. Tu manera natural "
            "de encarar la vida es frontal: prefieres intentar y ajustar sobre la marcha."
        ),
        "extended_meaning": (
            "En la tradición tropical inaugurada por Ptolomeo y recogida por Doroteo de Sidón, Aries abre el "
            "círculo del año solar exactamente en el equinoccio de marzo (0° de longitud eclíptica). Por ser "
            "Fuego Cardinal regido por Marte, simboliza la chispa del primer intento: esa fuerza honesta que "
            "rompe la inercia cuando un grupo lleva semanas dudando sin mover ficha. En la vida cotidiana "
            "aparece como la persona que se ofrece a probar el primer prototipo, dice en voz alta lo que todos "
            "callaban o prefiere caminar a paso vivo para despejar la cabeza. Su maduración psicológica "
            "(Rudhyar, Arroyo) no consiste en apagar su empuje, sino en distinguirlo de la prisa impulsiva: "
            "el coraje más efectivo combina iniciativa franca con escucha hacia quienes caminan al lado."
        ),
        "reflection": "¿Dónde te conviene dar el primer paso hoy sin esperar condiciones perfectas, y dónde te ayudaría contar hasta diez antes de reaccionar?",
        "sources": ["PTO-150", "DOR-075", "GEO-2019", "ARR-1975", "RUD-1936"],
    },
    {
        "index": 1,
        "id": "tauro",
        "name": "Tauro",
        "glyph": "♉\uFE0E",
        "element": "Tierra",
        "modality": "Fijo",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Venus",
        "modern_ruler": "Venus",
        "season_note": "Mes central de la primavera boreal: consolidación de la vida y la materia.",
        "keywords": ["Estabilidad", "Sensorialidad", "Constancia", "Valor"],
        "summary": "Energía de arraigo, paciencia constructiva, disfrute sensorial y lealtad hacia lo duradero.",
        "sun_meaning": (
            "Encuentras propósito construyendo bases sólidas, cultivando oficios duraderos y "
            "honrando el ritmo del cuerpo y los sentidos. La constancia es tu mayor fortaleza."
        ),
        "moon_meaning": (
            "Tu seguridad emocional depende de la calma, la previsibilidad y un entorno físico agradable. "
            "Procesas los cambios despacio, pero una vez que te comprometes eres profundamente fiel."
        ),
        "asc_meaning": (
            "Transmites serenidad, presencia firme y buen gusto práctico. Te tomas tu tiempo para "
            "evaluar personas y propuestas antes de abrirte o cambiar de rumbo."
        ),
        "extended_meaning": (
            "Como signo de Tierra Fija regido por Venus y exaltación clásica de la Luna, Tauro representa la "
            "capacidad humana de volver tangible lo que importa. Mientras otros signos celebran la novedad, "
            "Tauro pregunta con sentido común si una idea puede sostenerse el martes por la tarde, cómo se "
            "siente en el cuerpo y qué valor real deja con el tiempo. En lo cotidiano suele reconocerse en el "
            "cuidado por la buena mesa, los materiales nobles, el ahorro paciente o la calma imperturbable en "
            "medio del apuro ajeno. Su reto psicológico es no confundir estabilidad con rigidez: soltar una "
            "costumbre agotada a tiempo protege precisamente la paz que tanto aprecia."
        ),
        "reflection": "¿Qué parte de tu rutina te nutre de verdad y qué costumbre mantienes solo por inercia?",
        "sources": ["PTO-150", "LIL-1647", "GEO-2019", "ARR-1975", "RUD-1936"],
    },
    {
        "index": 2,
        "id": "geminis",
        "name": "Géminis",
        "glyph": "♊\uFE0E",
        "element": "Aire",
        "modality": "Mutable",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Mercurio",
        "modern_ruler": "Mercurio",
        "season_note": "Cierre de la primavera boreal: transición, polinización y variedad.",
        "keywords": ["Curiosidad", "Lenguaje", "Versatilidad", "Conexión"],
        "summary": "Energía mental ágil, diálogo vivo, aprendizaje continuo y puente entre ideas distintas.",
        "sun_meaning": (
            "Tu vitalidad florece al investigar, conversar, escribir y conectar mundos diversos. "
            "Necesitas variedad intelectual para no caer en el tedio."
        ),
        "moon_meaning": (
            "Comprendes lo que sientes poniéndolo en palabras o hablándolo con alguien de confianza. "
            "El humor, la lectura y el intercambio mental te devuelven equilibrio."
        ),
        "asc_meaning": (
            "Te acercas a la vida con preguntas, agilidad expresiva y mirada despierta. Las personas "
            "suelen percibirte accesible, observador y con facilidad para romper el hielo."
        ),
        "extended_meaning": (
            "Géminis es Aire Mutable bajo la regencia de Mercurio: la mente que observa, nombra, traduce y "
            "teje puentes entre personas o disciplinas que normalmente no conversarían entre sí. Lejos del "
            "estereotipo superficial, la tradición clásica y psicológica (Ptolomeo, Arroyo) lo asocia con el "
            "ingenio, el humor y la flexibilidad cognitiva que permite ver una situación desde dos ángulos a "
            "la vez. En el día a día se refleja en quien tiene tres libros empezados, enlaza anécdotas con "
            "rapidez y calma una reunión tensa con una pregunta oportuna. Su aprendizaje más fecundo consiste "
            "en elegir pausas de silencio y profundizar en un hilo concreto cuando el exceso de estímulos "
            "empieza a fragmentar su atención."
        ),
        "reflection": "¿Qué tema despierta hoy tu curiosidad genuina y cuál de tus múltiples intereses merece foco sostenido?",
        "sources": ["PTO-150", "VAL-175", "ARR-1975", "RUD-1936"],
    },
    {
        "index": 3,
        "id": "cancer",
        "name": "Cáncer",
        "glyph": "♋\uFE0E",
        "element": "Agua",
        "modality": "Cardinal",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Luna",
        "modern_ruler": "Luna",
        "season_note": "Comienza en el solsticio de junio: máxima luz boreal y gesto protector de la vida.",
        "keywords": ["Cuidado", "Memoria", "Intuición", "Pertenencia"],
        "summary": "Energía protectora, sensibilidad intuitiva, vínculo con las raíces y creación de refugio.",
        "sun_meaning": (
            "Tu identidad se expresa nutriendo, protegiendo lo que amas y creando espacios con "
            "sentido humano. Tu intuición capta el clima emocional antes que los argumentos lógicos."
        ),
        "moon_meaning": (
            "Aquí la Luna está en su domicilio clásico: sientes con gran hondura, memoria afectiva y "
            "empatía. Cuidar tus límites emocionales es esencial para no absorber tensiones ajenas."
        ),
        "asc_meaning": (
            "Afrontas lo nuevo con cautela perceptiva y calidez selectiva. Necesitas sentir confianza "
            "básica antes de mostrarte del todo, pero luego ofreces una hospitalidad genuina."
        ),
        "extended_meaning": (
            "Inaugurado por el solsticio de junio, Cáncer es Agua Cardinal: une la sensibilidad afectiva con "
            "una tenacidad protectora que a menudo sorprende a quien solo ve su costado tierno. Como domicilio "
            "de la Luna y exaltación de Júpiter, simboliza la memoria que conserva lo valioso, el instinto de "
            "crear hogar y la inteligencia emocional que percibe lo no dicho al entrar en una habitación. En lo "
            "cotidiano aparece en el gesto de preparar comida para alguien querido, recordar fechas significativas "
            "o defender ferozmente a los suyos. Su crecimiento psicológico consiste en hablar sus necesidades con "
            "claridad directa en lugar de replegarse tras el caparazón cuando algo duele."
        ),
        "reflection": "¿Qué te hace sentir verdaderamente en casa, y cómo puedes cuidar sin descuidarte?",
        "sources": ["PTO-150", "LIL-1647", "GEO-2019", "ARR-1975"],
    },
    {
        "index": 4,
        "id": "leo",
        "name": "Leo",
        "glyph": "♌\uFE0E",
        "element": "Fuego",
        "modality": "Fijo",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Sol",
        "modern_ruler": "Sol",
        "season_note": "Corazón del verano boreal: plenitud solar, irradiación y expresión visible.",
        "keywords": ["Creatividad", "Generosidad", "Autenticidad", "Calidez"],
        "summary": "Energía expresiva, nobleza de corazón, orgullo creativo y deseo de aportar luz propia.",
        "sun_meaning": (
            "Con el Sol en su domicilio clásico, brillas cuando creas desde la autenticidad, inspiras "
            "a otros con generosidad y te permites disfrutar del juego y el reconocimiento sano."
        ),
        "moon_meaning": (
            "Tus afectos son cálidos, leales y teatrales en el mejor sentido. Te nutre sentirte "
            "valorado con sinceridad y tener un canal creativo para expresar lo que llevas dentro."
        ),
        "asc_meaning": (
            "Irradias presencia, calidez y dignidad natural. Aunque internamente dudes, sueles entrar "
            "en escena con una energía abierta que invita a los demás a animarse."
        ),
        "extended_meaning": (
            "Domicilio solar y signo de Fuego Fijo, Leo simboliza el corazón creativo que desea dejar una "
            "huella viva y generosa en el mundo. En la lectura humanista de Rudhyar, Leo no trata de vanidad "
            "superficial sino del coraje de mostrarse tal cual uno es, celebrar el juego y animar el talento "
            "de los demás sin sentirse amenazado. En la vida diaria se manifiesta como hospitalidad radiante, "
            "lealtad en la amistad y orgullo por un trabajo hecho con alma propia. Su equilibrio maduro llega "
            "cuando la autoestima brota desde adentro —creando por alegría genuina— en vez de depender del "
            "aplauso inmediato."
        ),
        "reflection": "¿Qué proyecto o gesto creativo quieres hacer por pura alegría, más allá del aplauso externo?",
        "sources": ["PTO-150", "LIL-1647", "RUD-1936", "ARR-1975"],
    },
    {
        "index": 5,
        "id": "virgo",
        "name": "Virgo",
        "glyph": "♍\uFE0E",
        "element": "Tierra",
        "modality": "Mutable",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Mercurio",
        "modern_ruler": "Mercurio",
        "season_note": "Final del verano boreal: época de cosecha, selección y discernimiento práctico.",
        "keywords": ["Discernimiento", "Oficio", "Servicio útil", "Precisión"],
        "summary": "Energía analítica, mejora continua, atención al detalle y vocación de hacer las cosas bien.",
        "sun_meaning": (
            "Encuentras sentido mejorando procesos, cuidando la salud cotidiana y resolviendo problemas "
            "con inteligencia práctica. Tu reto es diferenciar la excelencia de la autocrítica excesiva."
        ),
        "moon_meaning": (
            "El orden, la claridad y sentirte útil calman tu sistema nervioso. Demuestras cariño con "
            "gestos concretos y atención minuciosa a lo que el otro necesita."
        ),
        "asc_meaning": (
            "Abordas el mundo observando primero, detectando matices y buscando coherencia. Transmites "
            "seriedad amable, discreción y capacidad de resolución."
        ),
        "extended_meaning": (
            "En la tradición clásica, Virgo es el único signo donde Mercurio tiene a la vez domicilio y "
            "exaltación: la inteligencia aplicada al oficio, la salud y la selección cuidadosa de lo que "
            "realmente sirve. Más allá del cliché del orden obsesivo, simboliza la mirada artesanal que "
            "detecta un pequeño fallo antes de que se vuelva problema y disfruta ayudando con soluciones "
            "tangibles. Cotidianamente aparece en quien revisa las instrucciones con calma, repara algo que "
            "otros tiraban o cuida los horarios de sueño y nutrición. Su principal liberación psicológica "
            "(Greene, Arroyo) es tratar su propia imperfección con la misma ternura práctica con la que "
            "ayuda a los demás."
        ),
        "reflection": "¿Dónde tu ojo crítico está ayudando a mejorar algo real, y dónde te conviene soltar el perfeccionismo?",
        "sources": ["PTO-150", "GEO-2019", "ARR-1975", "GRE-1976", "RUD-1936"],
    },
    {
        "index": 6,
        "id": "libra",
        "name": "Libra",
        "glyph": "♎\uFE0E",
        "element": "Aire",
        "modality": "Cardinal",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Venus",
        "modern_ruler": "Venus",
        "season_note": "Equinoccio de septiembre: equilibrio exacto entre día y noche.",
        "keywords": ["Armonía", "Justicia", "Vínculo", "Estética"],
        "summary": "Energía relacional, búsqueda de proporción, diplomacia inteligente y sensibilidad estética.",
        "sun_meaning": (
            "Tu propósito se activa en el diálogo de igual a igual, la mediación, el diseño armonioso "
            "y el sentido de justicia. Tu aprendizaje clave es tomar postura propia sin sacrificar tu voz."
        ),
        "moon_meaning": (
            "Necesitas entornos cordiales, belleza cotidiana y conversaciones respetuosas para sentirte "
            "en paz. El conflicto brusco te desgasta, pero evitarlo por completo acumula tensión."
        ),
        "asc_meaning": (
            "Te presentas con cortesía, escucha atenta y tacto social. Sueles buscar puentes y puntos "
            "en común antes de marcar diferencias."
        ),
        "extended_meaning": (
            "Libra comienza en el equinoccio de septiembre, cuando el día y la noche se equilibran sobre todo "
            "el planeta. Al combinar Aire Cardinal, regencia de Venus y exaltación clásica de Saturno, reúne "
            "sensibilidad estética con criterio ético y voluntad activa de construir acuerdos duraderos. En la "
            "vida cotidiana se reconoce en la capacidad de escuchar a dos partes enfrentadas sin humillar a "
            "ninguna, en el cuidado por el diseño de un espacio o en el rechazo instintivo a las injusticias. "
            "Su reto más humano es recordar que la verdadera armonía incluye el propio límite: decir «esto "
            "no me parece justo» a tiempo es mucho más sano que sonreír mientras se acumula cansancio."
        ),
        "reflection": "¿En qué decisión reciente buscaste agradar a todos en lugar de equilibrar también tu propia necesidad?",
        "sources": ["PTO-150", "GEO-2019", "ARR-1975", "RUD-1936"],
    },
    {
        "index": 7,
        "id": "escorpio",
        "name": "Escorpio",
        "glyph": "♏\uFE0E",
        "element": "Agua",
        "modality": "Fijo",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Marte",
        "modern_ruler": "Plutón",
        "season_note": "Corazón del otoño boreal: caída de hojas, transformación silenciosa y profundidad.",
        "keywords": ["Profundidad", "Transformación", "Veracidad", "Resiliencia"],
        "summary": "Energía intensa, mirada penetrante que atraviesa apariencias y capacidad de regeneración.",
        "sun_meaning": (
            "Te mueven la verdad sin maquillaje, los vínculos hondos y la investigación de lo oculto "
            "o complejo. Posees una gran capacidad para atravesar crisis y renacer más lúcido."
        ),
        "moon_meaning": (
            "Sientes con intensidad concentrada y valoras la privacidad emocional. Cuando confías, tu "
            "lealtad es total; soltar el control y perdonar con límites sanos es tu gran liberación."
        ),
        "asc_meaning": (
            "Tu presencia suele ser magnética, reservada y muy perceptiva. Antes de exponerte, lees el "
            "ambiente y las intenciones subyacentes con notable agudeza."
        ),
        "extended_meaning": (
            "Agua Fija regida tradicionalmente por Marte y en la lectura moderna acompañada por Plutón, "
            "Escorpio simboliza la valentía de mirar lo que otros prefieren barrer bajo la alfombra: duelos, "
            "deseos intensos, motivaciones ocultas y procesos de transformación real. En lugar de temerle "
            "como en horóscopos sensacionalistas, Liz Greene lo describe como la inteligencia emocional que "
            "sabe atravesar crisis con temple y acompañar a otros en momentos difíciles sin asustarse. En lo "
            "cotidiano brilla en la investigación profunda, la psicoterapia, la lealtad incondicional y la "
            "honestidad sin rodeos. Su aprendizaje clave es abrir ventanas de confianza cuando ya no hace "
            "falta estar en guardia."
        ),
        "reflection": "¿Qué verdad incómoda, si la miras de frente hoy, te devolvería paz y energía?",
        "sources": ["PTO-150", "LIL-1647", "GRE-1976", "ARR-1975"],
    },
    {
        "index": 8,
        "id": "sagitario",
        "name": "Sagitario",
        "glyph": "♐\uFE0E",
        "element": "Fuego",
        "modality": "Mutable",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Júpiter",
        "modern_ruler": "Júpiter",
        "season_note": "Final del otoño boreal: mirada al horizonte amplio y fuego interior antes del invierno.",
        "keywords": ["Horizonte", "Sentido", "Libertad", "Entusiasmo"],
        "summary": "Energía expansiva, amor por aprender y viajar, búsqueda filosófica y optimismo franco.",
        "sun_meaning": (
            "Tu vitalidad crece cuando exploras nuevas culturas, ideas amplias o propósitos éticos "
            "que den sentido al conjunto. Necesitas espacio para crecer y no sentirte encerrado."
        ),
        "moon_meaning": (
            "Te reconfortan el aire libre, la perspectiva amplia, el buen humor y la sensación de "
            "posibilidad abierta. Cuando te agobias, cambiar de paisaje o aprender algo nuevo te renueva."
        ),
        "asc_meaning": (
            "Encaras la vida con franqueza, curiosidad optimista y espíritu aventurero. Sueles inspirar "
            "a otros a ver el cuadro grande por encima de los pequeños obstáculos."
        ),
        "extended_meaning": (
            "Domicilio diurno de Júpiter y signo de Fuego Mutable, Sagitario representa la flecha de la "
            "curiosidad dirigida hacia un horizonte más amplio que la rutina inmediata. Mientras Géminis "
            "reúne datos cercanos, Sagitario busca el relato mayor: filosofía, viajes, idiomas, enseñanza, "
            "ética y sentido del humor ante los tropiezos humanos. En la vida diaria se nota en esa energía "
            "contagiosa que convierte un imprevisto en anécdota y anima a otros a soñar en grande. Su "
            "equilibrio maduro consiste en combinar su franqueza entusiasta con tacto al escuchar y con "
            "paciencia para sostener los pasos pequeños que concretan una gran visión."
        ),
        "reflection": "¿Qué convicción o horizonte te entusiasma ahora, y qué detalle práctico necesita para aterrizar?",
        "sources": ["PTO-150", "DOR-075", "ARR-1975", "RUD-1936"],
    },
    {
        "index": 9,
        "id": "capricornio",
        "name": "Capricornio",
        "glyph": "♑\uFE0E",
        "element": "Tierra",
        "modality": "Cardinal",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Saturno",
        "modern_ruler": "Saturno",
        "season_note": "Comienza en el solsticio de diciembre: la noche más larga y el retorno paciente de la luz.",
        "keywords": ["Estructura", "Responsabilidad", "Maestría", "Largo plazo"],
        "summary": "Energía sobria, visión estratégica, integridad y capacidad de construir obras que perduran.",
        "sun_meaning": (
            "Te realizas asumiendo metas exigentes con paciencia, criterio realista y sentido del deber. "
            "Con el tiempo descubres que el descanso y la ternura también sostienen tu ambición."
        ),
        "moon_meaning": (
            "Afrontas las emociones con reserva y madurez temprana. Te da calma saber que tienes "
            "recursos propios y un plan claro; compartir tus vulnerabilidades con gente segura te alivia."
        ),
        "asc_meaning": (
            "Proyectas compostura, seriedad confiable y autonomía. Las personas suelen acudir a ti "
            "cuando hace falta criterio sereno y capacidad de organización."
        ),
        "extended_meaning": (
            "Inaugurado por el solsticio de diciembre, Capricornio es Tierra Cardinal regida por Saturno y "
            "exaltación de Marte: simboliza la estrategia paciente que sabe escalar una montaña paso a paso "
            "sin perder la calma cuando el clima cambia. Lejos de ser frío o puramente materialista, Liz "
            "Greene destaca que Capricornio suele albergar un profundo sentido del honor, un humor seco "
            "excelente y el deseo de construir algo verdaderamente útil que resista el paso de los años. En "
            "lo cotidiano es quien mantiene la cabeza fría en una mudanza o crisis laboral. Su aprendizaje más "
            "sanador es permitir que otros también sostengan peso y celebrar cada cima sin correr de inmediato "
            "a la siguiente."
        ),
        "reflection": "¿Qué meta de largo plazo merece tu disciplina hoy, y qué carga ajena puedes dejar de cargar?",
        "sources": ["PTO-150", "GEO-2019", "GRE-1976", "ARR-1975"],
    },
    {
        "index": 10,
        "id": "acuario",
        "name": "Acuario",
        "glyph": "♒\uFE0E",
        "element": "Aire",
        "modality": "Fijo",
        "polarity": "Activa (Diurna)",
        "traditional_ruler": "Saturno",
        "modern_ruler": "Urano",
        "season_note": "Corazón del invierno boreal: claridad fría, visión colectiva y preparación del porvenir.",
        "keywords": ["Independencia", "Innovación", "Comunidad", "Objetividad"],
        "summary": "Energía libre, pensamiento original, conciencia social y mirada adelantada a su tiempo.",
        "sun_meaning": (
            "Tu identidad se afirma cuando piensas por cuenta propia, cuestionas inercias injustas "
            "y colaboras en redes o proyectos con impacto colectivo."
        ),
        "moon_meaning": (
            "Necesitas libertad emocional y amistad intelectual dentro de tus vínculos. Sueles tomar "
            "distancia para comprender lo que sientes antes de expresarlo."
        ),
        "asc_meaning": (
            "Te acercas al mundo con originalidad, apertura mental y cierta distancia amistosa. "
            "Aprecias los entornos donde cada persona puede ser distinta sin presiones."
        ),
        "extended_meaning": (
            "Aire Fijo con doble mirada histórica —domicilio diurno de Saturno en la tradición antigua y "
            "asociado a Urano en la astrología moderna—, Acuario une rigor sistemático con espíritu inventivo "
            "y vocación comunitaria. Simboliza la capacidad de dar un paso atrás para observar las normas "
            "sociales con objetividad y preguntarse: «¿y si probáramos una forma más justa o inteligente de "
            "hacer esto?». En la vida cotidiana brilla en proyectos colaborativos, amistades diversas, ciencia, "
            "tecnología abierta y defensa de la libertad personal. Su reto humano es no refugiarse tanto en "
            "las ideas abstractas que descuide la calidez imperfecta del uno a uno."
        ),
        "reflection": "¿Dónde tu mirada independiente aporta una solución fresca, y dónde te conviene acercarte más al plano afectivo?",
        "sources": ["PTO-150", "BREN-2017", "GRE-1976", "RUD-1936"],
    },
    {
        "index": 11,
        "id": "piscis",
        "name": "Piscis",
        "glyph": "♓\uFE0E",
        "element": "Agua",
        "modality": "Mutable",
        "polarity": "Receptiva (Nocturna)",
        "traditional_ruler": "Júpiter",
        "modern_ruler": "Neptuno",
        "season_note": "Final del invierno boreal: deshielo, disolución de límites rígidos y sueño fértil.",
        "keywords": ["Empatía", "Imaginación", "Compasión", "Síntesis"],
        "summary": "Energía poética, sensibilidad porosa, intuición artística y comprensión compasiva.",
        "sun_meaning": (
            "Tu vitalidad se nutre del arte, la contemplación, la empatía y los propósitos que "
            "trascienden el ego. Combinar tu imaginación con anclas cotidianas potencia tus dones."
        ),
        "moon_meaning": (
            "Percibes sutilezas, atmósferas y estados de ánimo con facilidad asombrosa. Necesitas "
            "pausas en silencio, música o naturaleza para decantar lo que es tuyo y lo que es del entorno."
        ),
        "asc_meaning": (
            "Tu presencia transmite suavidad, receptividad y matiz imaginativo. Te adaptas con fluidez "
            "a distintos ambientes y sueles despertar confianza y confidencia."
        ),
        "extended_meaning": (
            "Cierre del círculo tropical, Piscis es Agua Mutable regida tradicionalmente por Júpiter, "
            "exaltación de Venus y en la astrología moderna vinculada a Neptuno. Simboliza la síntesis final "
            "donde las fronteras rígidas se ablandan para dar paso a la música, la compasión, la poesía y el "
            "descanso profundo. En lo cotidiano suele reconocerse en una escucha sin juicios, una imaginación "
            "muy fértil o la capacidad de percibir el trasfondo emocional de una historia con apenas dos "
            "frases. Su sabiduría práctica consiste en proteger esa sensibilidad porosa con pequeños anclajes "
            "de Tierra —descanso, horarios claros y límites amables— para que la inspiración no se disperse."
        ),
        "reflection": "¿Qué inspiración o intuición merece un espacio concreto en tu semana, y qué límite sano protege tu calma?",
        "sources": ["PTO-150", "GEO-2019", "GRE-1976", "ARR-1975"],
    },
]

PLANETS_META: dict[str, dict] = {
    "Sol": {
        "id": "sol",
        "glyph": "☉",
        "category": "Luminaria",
        "question": "¿Cuál es mi centro vital, mi propósito y cómo brillo?",
        "astronomy": "Estrella central del Sistema Solar; su posición aparente sobre la eclíptica define las estaciones y el signo solar.",
        "plain_meaning": "Representa la conciencia central, la vitalidad, la dirección de vida y el impulso creativo de llegar a ser uno mismo.",
        "extended_meaning": (
            "En la astrología humanista (Dane Rudhyar), el Sol no es una etiqueta estática que «ya eres» al "
            "nacer, sino un proceso de toda la vida: llegar a expresar con autenticidad tus valores y tu energía "
            "creativa. Mientras la Luna refleja tus reflejos emocionales automáticos, el Sol representa el acto "
            "consciente de elegir hacia dónde quieres dirigir tu atención. En las tradiciones clásicas de Ptolomeo "
            "y Doroteo de Sidón, su posición sobre o bajo el horizonte también determina si una carta es diurna "
            "o nocturna (secta)."
        ),
        "retrograde_note": "El Sol nunca retrograda desde nuestra perspectiva geocéntrica.",
        "retrograde_natal_vs_transit": (
            "Hecho astronómico (IAU/NASA): al ser la Tierra la que orbita alrededor del Sol en un solo sentido, "
            "el Sol siempre avanza de forma directa a lo largo de la eclíptica (~1° por día). Nunca aparece "
            "retrógrado ni en una carta natal ni en los tránsitos."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "DOR-075", "RUD-1936"],
    },
    "Luna": {
        "id": "luna",
        "glyph": "☽",
        "category": "Luminaria",
        "question": "¿Qué necesito para sentirme seguro, cuidado y en calma?",
        "astronomy": "Satélite natural de la Tierra; recorre todo el zodíaco en ~27,3 días (mes sidéreo) y cambia de signo cada ~2,5 días.",
        "plain_meaning": "Simboliza el mundo emocional, los hábitos cotidianos, la memoria afectiva, la intuición y las reacciones instintivas.",
        "extended_meaning": (
            "La Luna es el astro más rápido del mapa y el que más se relaciona con la vida íntima: cómo te "
            "calmas tras un día agotador, qué tipo de ambiente te hace sentir en casa y qué recuerdos afectivos "
            "guían tus respuestas espontáneas. Tanto en la astrología psicológica moderna (Arroyo) como en el "
            "Jyotish védico clásico (BPHS), conocer el signo lunar suele explicar mucho mejor la sensibilidad "
            "diaria que el signo solar por sí solo."
        ),
        "retrograde_note": "La Luna nunca retrograda desde nuestra perspectiva geocéntrica.",
        "retrograde_natal_vs_transit": (
            "Hecho astronómico (IAU/NASA): como la Luna orbita directamente alrededor de la Tierra, su movimiento "
            "aparente sobre la eclíptica es siempre directo (~13° por día). Nunca es retrógrada ni natalmente "
            "ni en tránsito; en su lugar cambia de fase cada ~29,5 días (ciclo sinódico)."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "BPHS", "ARR-1975"],
    },
    "Mercurio": {
        "id": "mercurio",
        "glyph": "☿",
        "category": "Planeta personal",
        "question": "¿Cómo pienso, aprendo, converso y tomo decisiones diarias?",
        "astronomy": "Planeta más cercano al Sol; nunca se aleja más de ~28° del Sol visto desde la Tierra.",
        "plain_meaning": "Gobierna el lenguaje, la curiosidad, el razonamiento, la escritura, el intercambio y la coordinación práctica.",
        "extended_meaning": (
            "Mercurio describe el puente entre lo que percibes y cómo lo traduces en palabras, notas, decisiones "
            "y conversaciones. Por no alejarse nunca más de 28° del Sol, en tu carta natal siempre estará en el "
            "mismo signo que tu Sol o en uno de los dos signos vecinos —explicando por qué dos personas del "
            "mismo signo solar pueden conversar y aprender con estilos completamente distintos."
        ),
        "retrograde_note": (
            "Mercurio retrógrado es un efecto óptico normal (ocurre 3 veces al año cuando la Tierra y Mercurio "
            "se adelantan en sus órbitas). Tradicionalmente no es 'mala suerte': invita a revisar, releer, "
            "confirmar acuerdos y repensar en lugar de apurarse."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~19% de las personas): nacer con Mercurio retrógrado NO indica dificultad mental "
            "ni mala suerte; la astrología psicológica (Hand, Brady) lo lee como una mente más reflexiva que "
            "prefiere madurar ideas hacia adentro, revisar borradores y pensar con ángulo propio antes de hablar. "
            "En tránsito (~3 semanas, 3 veces al año): es un periodo colectivo temporal que simboliza revisar "
            "mensajes, confirmar citas y releer acuerdos con calma —sin atribuirle supersticiosamente fallos "
            "técnicos, como recordaba Kepler."
        ),
        "sources": ["SWISS", "IAU-NASA", "KEP-1609", "PTO-150", "HAN-1976", "BRA-1992"],
    },
    "Venus": {
        "id": "venus",
        "glyph": "♀",
        "category": "Planeta personal",
        "question": "¿Qué valoro, cómo doy y recibo afecto y qué me parece bello?",
        "astronomy": "Segundo planeta desde el Sol; nunca se separa más de ~48° del Sol visto desde la Tierra.",
        "plain_meaning": "Expresa el estilo afectivo, el gusto estético, el placer, el deseo de armonía y la relación con los valores y recursos.",
        "extended_meaning": (
            "Venus simboliza lo que atrae tu corazón y despierta disfrute genuino: la música que eliges, la forma "
            "en que demuestras cariño, el tipo de belleza que te serena y los criterios con los que cuidas tu "
            "tiempo y tu dinero. En la tradición clásica (Ptolomeo, Al-Biruni, Lilly) se la relaciona con la "
            "concordia y la diplomacia; en lectura psicológica ayuda a reconocer qué necesitas realmente para "
            "sentirte querido y valorado."
        ),
        "retrograde_note": (
            "Cuando Venus retrograda (cada ~18 meses durante ~40 días), la tradición sugiere revisar deseos, "
            "vínculos y criterios de valor hacia adentro antes de grandes cambios estéticos o afectivos."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~7% de las personas, el retrógrado menos frecuente): suele describir un criterio "
            "estético y afectivo muy personal e independiente de modas externas; personas que evalúan vínculos "
            "y valores hacia adentro con gran hondura antes de abrirse. En tránsito (~40 días cada 18 meses): "
            "marca una temporada pasajera propicia para revisar acuerdos afectivos, gustos y presupuesto en vez "
            "de precipitar decisiones impulsivas."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "BIR-1029", "ARR-1975", "BRA-1992"],
    },
    "Marte": {
        "id": "marte",
        "glyph": "♂",
        "category": "Planeta personal",
        "question": "¿Cómo actúo, pongo límites, defiendo lo mío y canalizo la energía?",
        "astronomy": "Primer planeta exterior a la órbita terrestre; completa una vuelta zodiacal en casi 2 años.",
        "plain_meaning": "Simboliza la iniciativa, el coraje, el deseo activo, la afirmación personal y cómo manejamos el conflicto o el esfuerzo.",
        "extended_meaning": (
            "Marte representa el motor que te mueve a levantarte y defender lo que importa: cómo inicias tareas, "
            "cómo expresas el desacuerdo y de qué manera recuperas vitalidad física. Aunque la tradición antigua "
            "lo catalogó como planeta exigente por su vínculo con la fricción, en lectura moderna (Arroyo, "
            "Greene) se valora como la energía imprescindible para poner límites claros, sostener la valentía "
            "cotidiana y transformar la frustración en acción constructiva."
        ),
        "retrograde_note": (
            "Marte retrógrado (cada ~2 años) sugiere redirigir la acción hacia estrategias internas, "
            "revisar dónde gastamos energía y evitar luchas impulsivas."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~9% de las personas): indica que la iniciativa y el enojo suelen procesarse "
            "primero en el mundo interior y salen de forma estratégica, creativa o muy medida más que por "
            "impulso frontal; aprender a afirmar límites sin culpa es una de sus mayores fortalezas. En tránsito "
            "(~2 meses cada ~26 meses): simboliza una pausa temporal para recalibrar estrategias, descansar el "
            "cuerpo y revisar qué batallas merecen realmente tu energía."
        ),
        "sources": ["SWISS", "IAU-NASA", "KEP-1609", "PTO-150", "LIL-1647", "BRA-1992"],
    },
    "Júpiter": {
        "id": "jupiter",
        "glyph": "♃",
        "category": "Planeta social",
        "question": "¿Dónde crezco, confío, enseño y encuentro sentido amplio?",
        "astronomy": "Mayor planeta del Sistema Solar; tarda ~11,86 años en recorrer los 12 signos (~1 año por signo).",
        "plain_meaning": "Asociado con la expansión, la generosidad, el aprendizaje superior, la ética y las oportunidades de crecimiento.",
        "extended_meaning": (
            "Júpiter actúa como puente entre lo personal y lo social: señala cómo construyes una visión del mundo "
            "con sentido, qué te entusiasma aprender o enseñar y de qué manera confías en la vida. En los textos "
            "clásicos (Doroteo, Valens, Al-Biruni) se asocia a la benevolencia y el consejo sabio; en la mirada "
            "contemporánea recuerda también vigilar los excesos de optimismo para que la expansión tenga raíces."
        ),
        "retrograde_note": (
            "Júpiter retrograda ~4 meses al año; en astrología reflexiva enfatiza el crecimiento interior, "
            "la filosofía personal y la revisión de expectativas demasiado amplias."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~30% de las personas, completamente habitual): nacer con Júpiter retrógrado NO "
            "significa «menos suerte»; la astrología psicológica (Hand, Brady, George) lo describe como una "
            "brújula ética y filosófica que crece hacia adentro, confiando más en el criterio propio y el estudio "
            "profundo que en las promesas o aplausos externos. En tránsito (~4 meses cada año): invita "
            "temporalmente a consolidar lo aprendido y revisar si un proyecto está creciendo demasiado rápido."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "DOR-075", "GEO-2019", "HAN-1976", "BRA-1992"],
    },
    "Saturno": {
        "id": "saturno",
        "glyph": "♄",
        "category": "Planeta social",
        "question": "¿Dónde construyo madurez, disciplina, límites y maestría real?",
        "astronomy": "Último planeta visible a simple vista en la antigüedad; tarda ~29,5 años en dar la vuelta al zodíaco (~2,5 años por signo).",
        "plain_meaning": "Representa la estructura, el tiempo, la responsabilidad, los límites saludables y los logros que requieren esfuerzo paciente.",
        "extended_meaning": (
            "Liz Greene revolucionó la lectura de Saturno al mostrar que allí donde sentimos inicialmente reserva, "
            "exigencia o respeto ante el tiempo es justamente donde podemos desarrollar nuestra mayor maestría "
            "adulta. Saturno no busca restringir por capricho: simboliza la realidad concreta, los oficios que "
            "mejoran con los años y la tranquilidad que llega cuando construyes una estructura honesta y propia."
        ),
        "retrograde_note": (
            "Saturno retrograda ~4,5 meses al año; invita a revisar compromisos, estructuras internas y "
            "la diferencia entre responsabilidad genuina y autoexigencia rígida."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~36% de las personas): nacer con Saturno retrógrado suele manifestarse como una "
            "exigencia interna muy fuerte y una necesidad de construir tus propias reglas en lugar de aceptar "
            "autoridad externa sin cuestionarla; con la madurez se convierte en sólida autosuficiencia. En "
            "tránsito (~4,5 meses al año): propone una revisión temporal de plazos, cargas y compromisos antes "
            "de asumir nuevas responsabilidades."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "GEO-2019", "GRE-1976", "BRA-1992"],
    },
    "Urano": {
        "id": "urano",
        "glyph": "♅",
        "category": "Planeta transpersonal",
        "question": "¿Dónde busco libertad, innovación y romper rutinas obsoletas?",
        "astronomy": "Descubierto telescópicamente en 1781; tarda ~84 años en completar su órbita (~7 años por signo).",
        "plain_meaning": "Planeta generacional y de individuación: señala originalidad, cambios súbitos, independencia y pensamiento libre.",
        "extended_meaning": (
            "Al permanecer cerca de siete años en cada signo, el signo de Urano es compartido por toda una "
            "generación; lo que lo vuelve personal en tu carta es la casa donde cae y los aspectos cerrados que "
            "forma con tu Sol, Luna, Ascendente o planetas personales. En la tradición humanista (Rudhyar, Greene) "
            "simboliza el despertar de la autenticidad cuando un molde social ya no permite respirar."
        ),
        "retrograde_note": (
            "Urano retrograda ~5 meses al año; en cartas natales es muy común (~40% de las personas) "
            "y acentúa una necesidad más silenciosa o interna de autenticidad."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~41% de la población mundial): es tan frecuente que nunca debe leerse como una "
            "anomalía; suele indicar que los cambios y la originalidad se gestan primero en silencio interior "
            "antes de hacerse visibles afuera. En tránsito (~5 meses cada año): ralentiza simbólicamente los "
            "procesos de renovación para asimilar cambios recientes sin perder el equilibrio."
        ),
        "sources": ["SWISS", "IAU-NASA", "RUD-1936", "GRE-1976", "BRA-1992"],
    },
    "Neptuno": {
        "id": "neptuno",
        "glyph": "♆",
        "category": "Planeta transpersonal",
        "question": "¿Dónde fluyen mi imaginación, mi empatía y mis ideales?",
        "astronomy": "Descubierto en 1846 mediante cálculo matemático; tarda ~165 años en recorrer el zodíaco (~14 años por signo).",
        "plain_meaning": "Simboliza los sueños, la inspiración artística, la compasión y la disolución de fronteras — también advierte sobre idealizaciones.",
        "extended_meaning": (
            "Neptuno recorre un signo durante unos catorce años, dibujando la sensibilidad artística y los grandes "
            "anhelos de toda una época. A nivel individual (casa y aspectos), Liz Greene lo vincula con la "
            "empatía profunda, la música, el cine y la búsqueda de algo más grande que el ego, recordando a la "
            "vez la utilidad de mantener los pies en la tierra frente a promesas demasiado difusas."
        ),
        "retrograde_note": (
            "Neptuno retrograda ~5 meses al año; orienta la sensibilidad hacia el mundo interior, "
            "los sueños y la intuición privada."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~43% de las personas): nacer con Neptuno retrógrado es completamente normal "
            "(casi la mitad de tu generación lo tiene así); en lectura psicológica acentúa una vida imaginativa "
            "rica y reservada, junto con una intuición fina para notar cuándo una idealización no coincide con "
            "la realidad. En tránsito (~5 meses al año): ofrece un respiro temporal donde la niebla se asienta "
            "y resulta más fácil contrastar sueños con hechos cotidianos."
        ),
        "sources": ["SWISS", "IAU-NASA", "GRE-1976", "HAN-1976", "BRA-1992"],
    },
    "Plutón": {
        "id": "pluton",
        "glyph": "♇",
        "category": "Planeta transpersonal",
        "question": "¿Qué procesos profundos me transforman y renuevan?",
        "astronomy": "Planeta enano del cinturón de Kuiper descubierto en 1930; órbita elíptica de ~248 años (12 a 30 años por signo).",
        "plain_meaning": "En astrología psicológica moderna señala procesos de transformación profunda, poder personal, crisis que cierran ciclos y regeneración.",
        "extended_meaning": (
            "Astronómicamente reclasificado por la IAU en 2006 como planeta enano, Plutón sigue usándose en la "
            "astrología psicológica moderna (Greene, Hand) como símbolo de los ciclos largos de transformación "
            "generacional y de la resiliencia íntima. Su casa natal y aspectos estrechos señalan ámbitos donde "
            "aprendes a soltar viejas pieles, mirar las cosas sin ingenuidad y ejercer un poder personal sereno."
        ),
        "retrograde_note": (
            "Plutón retrograda ~5–6 meses al año; en una carta natal suele indicar procesos de transformación "
            "intensos que se gestan primero en la intimidad."
        ),
        "retrograde_natal_vs_transit": (
            "En la carta natal (~45% de las personas): casi la mitad de la población nace con Plutón retrógrado "
            "porque pasa casi medio año en movimiento aparente hacia atrás. Psicológicamente enfatiza una "
            "transformación silenciosa y privada que suele madurar durante tiempo antes de mostrarse al mundo. "
            "En tránsito (~5–6 meses cada año): da margen para digerir cambios profundos a un ritmo más pausado."
        ),
        "sources": ["SWISS", "IAU-NASA", "GRE-1976", "HAN-1976", "BRA-1992"],
    },
    "Nodo Norte": {
        "id": "nodo_norte",
        "glyph": "☊",
        "category": "Punto lunar",
        "question": "¿Hacia qué cualidades nuevas estoy invitado a crecer?",
        "astronomy": "No es un planeta físico, sino el punto matemático donde la órbita de la Luna cruza la eclíptica hacia el norte (relacionado con los eclipses).",
        "plain_meaning": "En astrología evolutiva y védica (Rahu), el Nodo Norte señala territorio de aprendizaje y expansión fuera de la zona de confort habitual.",
        "extended_meaning": (
            "Siempre acompañado en el signo exactamente opuesto (180°) por el Nodo Sur, el eje nodal se lee como "
            "una brújula de equilibrio: el Nodo Sur simboliza hábitos conocidos y talentos automáticos que ya "
            "dominas, mientras el Nodo Norte apunta hacia experiencias nuevas que te enriquecen al aprenderlas. "
            "Astronómicamente es el eje que hace posibles los eclipses solares y lunares cuando coincide con las "
            "lunas nuevas o llenas."
        ),
        "retrograde_note": "Los nodos lunares se desplazan casi siempre en sentido retrógrado (~18,6 años por ciclo completo).",
        "retrograde_natal_vs_transit": (
            "Hecho astronómico (IAU/NASA): a diferencia de los planetas, el movimiento natural del eje nodal es "
            "retrógrado casi todo el año (por precesión de la órbita lunar, completando una vuelta cada ~18,6 "
            "años). Por eso ver una ℞ junto al Nodo Norte en la carta natal es lo completamente normal; solo "
            "breves oscilaciones del Nodo Verdadero lo muestran momentáneamente directo."
        ),
        "sources": ["SWISS", "IAU-NASA", "BPHS", "RUD-1936", "BRA-1992"],
    },
}

HOUSES_META: list[dict] = [
    {
        "number": 1,
        "name": "Casa I · El Ascendente",
        "area": "Identidad visible, presencia, cuerpo y forma de iniciar",
        "plain_meaning": "Es la puerta de entrada de tu carta: cómo te muestras al mundo, tu primera impresión y la lente con la que abordas la vida.",
        "extended_meaning": (
            "En la tradición antigua (Valens, Doroteo y Demetra George), la Casa I se llamaba el «Timón» "
            "(Horoskopos) porque gobierna la vitalidad física y la dirección general con la que navegas el mundo. "
            "Howard Sasportas (1985) la describe como la portada de un libro y el modo instintivo en que entras "
            "en una habitación nueva: un Ascendente en Virgo observa detalles antes de hablar; uno en Sagitario "
            "sonríe y abre conversación con amplitud. Todo planeta en Casa I colorea directamente tu presencia "
            "cotidiana."
        ),
        "reflection": "¿Qué primera energía pones en marcha cuando llegas a un entorno nuevo?",
        "sources": ["VAL-175", "DOR-075", "BREN-2017", "GEO-2019", "SAS-1985", "RUD-1936"],
    },
    {
        "number": 2,
        "name": "Casa II · Recursos y Valores",
        "area": "Economía personal, talentos prácticos y autoestima material",
        "plain_meaning": "Habla de cómo generas sustento, qué valoras de verdad y qué te brinda estabilidad concreta en el día a día.",
        "extended_meaning": (
            "Clásicamente denominada la «Puerta de Hades» por preceder al Ascendente y sostener la vida material "
            "(George, Lilly), la Casa II muestra los medios tangibles con los que te sostienes: ingresos, bienes, "
            "habilidades cobrables y administración diaria. Sasportas amplía su mirada al plano psicológico: lo que "
            "posees y cómo cuidas tus recursos refleja también tu sentido de valía personal y qué necesitas para "
            "sentir suelo firme bajo los pies."
        ),
        "reflection": "¿Qué habilidades propias sostienen tu bienestar más allá del dinero?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 3,
        "name": "Casa III · Comunicación y Entorno Cercano",
        "area": "Aprendizaje cotidiano, escritura, hermanos, vecinos y viajes cortos",
        "plain_meaning": "Muestra cómo procesas información cercana, cómo conversas y cómo te vinculas con tu entorno diario.",
        "extended_meaning": (
            "En la astrología helenística (Valens, Demetra George), la Casa III era el «Lugar de la Diosa» y "
            "gozo de la Luna, ligado a los desplazamientos habituales, hermanos, correspondencia y rituales "
            "cotidianos. Para Howard Sasportas (1985), simboliza nuestra educación temprana y la manera en que "
            "traducimos el entorno inmediato en lenguaje: cómo escuchas, explicas una idea en una reunión, te "
            "llevas con tu barrio o aprendes habilidades prácticas."
        ),
        "reflection": "¿Qué conversación o aprendizaje cotidiano merece más atención?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 4,
        "name": "Casa IV · Raíces y Hogar",
        "area": "Familia de origen, privacidad, hogar interior y memoria",
        "plain_meaning": "Representa la base emocional más íntima: tu historia familiar, tu sentido de pertenencia y el espacio donde descansas.",
        "extended_meaning": (
            "Vinculada al Fondo del Cielo (IC), el punto más profundo bajo el horizonte, la Casa IV simboliza "
            "tanto en los textos clásicos (Doroteo, Valens, George) como en Sasportas las raíces de donde vienes: "
            "la casa de la infancia, la memoria familiar, la herencia emocional y el tipo de refugio que construyes "
            "de adulto. Es el lugar al que regresas cuando cierras la puerta al final del día para quitarte la "
            "armadura social."
        ),
        "reflection": "¿Qué herencia emocional quieres conservar y cuál prefieres transformar?",
        "sources": ["VAL-175", "DOR-075", "GEO-2019", "SAS-1985", "RUD-1936"],
    },
    {
        "number": 5,
        "name": "Casa V · Creatividad y Disfrute",
        "area": "Expresión personal, juego, romances, arte e hijos",
        "plain_meaning": "Es el escenario de lo que haces por placer y autenticidad: hobbies, creación artística, afectos gozosos y vitalidad.",
        "extended_meaning": (
            "Llamada «Buena Fortuna» y gozo de Venus en la tradición antigua (Valens, George), la Casa V abarca "
            "todo aquello que creas y disfrutas desde el entusiasmo espontáneo: arte, juegos, romances, crianza "
            "y tiempo libre sin fines puramente utilitarios. Sasportas recuerda que una Casa V desatendida vuelve "
            "gris la rutina; cultivarla significa reservar horas para hacer cosas por el puro placer de crearlas."
        ),
        "reflection": "¿Qué actividad te hace perder la noción del tiempo por puro disfrute?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 6,
        "name": "Casa VI · Rutina, Oficio y Salud",
        "area": "Hábitos diarios, trabajo cotidiano, bienestar físico y servicio",
        "plain_meaning": "Describe tu relación con la organización, los cuidados del cuerpo, las tareas diarias y cómo haces funcionar la vida práctica.",
        "extended_meaning": (
            "En los textos clásicos (George, Lilly) la Casa VI se asociaba al esfuerzo laboral exigente y a la "
            "vulnerabilidad física cuando descuidamos el cuerpo. Howard Sasportas (1985) la traduce a una clave "
            "muy útil para la vida diaria: es el taller donde el cuerpo y la agenda se encuentran. Aquí se ve cómo "
            "organizas tu semana, cómo cuidas sueño, alimentación y mascotas, y cómo el trabajo cotidiano puede "
            "convertirse en un oficio que te ordene en vez de agotarte."
        ),
        "reflection": "¿Qué pequeño hábito diario tendría el mayor impacto positivo en tu energía?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 7,
        "name": "Casa VII · Vínculos y Alianzas",
        "area": "Pareja, socios, acuerdos uno a uno y espejo relacional",
        "plain_meaning": "Es el punto opuesto al Ascendente (Descendente): muestra qué buscas en relaciones comprometidas y cómo construyes acuerdos.",
        "extended_meaning": (
            "Situada sobre el horizonte oeste (Descendente), la Casa VII representa tradicionalmente el matrimonio, "
            "las sociedades y los contratos uno a uno (Valens, Doroteo, George). Desde la psicología de Sasportas "
            "y Rudhyar, funciona además como un espejo fascinante: a menudo nos atraen personas que encarnan el "
            "signo de nuestra Casa VII porque reflejan cualidades complementarias que estamos invitados a integrar "
            "con mayor conciencia en nosotros mismos."
        ),
        "reflection": "¿Qué cualidad admiras en tus vínculos cercanos que también refleja algo tuyo?",
        "sources": ["VAL-175", "DOR-075", "GEO-2019", "SAS-1985", "RUD-1936"],
    },
    {
        "number": 8,
        "name": "Casa VIII · Transformación y Recursos Compartidos",
        "area": "Confianza profunda, finanzas conjuntas, crisis y renovación",
        "plain_meaning": "Aborda los intercambios profundos, el manejo de lo compartido, los duelos y la capacidad psicológica de renacer tras cambios intensos.",
        "extended_meaning": (
            "Históricamente ligada a los recursos de otros —herencias, impuestos, finanzas de pareja— y a los "
            "cierres de ciclo (Valens, Demetra George), la Casa VIII fue reinterpretada con gran calidez por "
            "Sasportas y Liz Greene como el territorio de la intimidad sin máscaras. Habla de lo que ocurre "
            "cuando dos vidas se entrelazan de verdad: confianza, vulnerabilidad, acuerdos económicos compartidos "
            "y la capacidad de atravesar pérdidas o crisis saliendo con mayor lucidez."
        ),
        "reflection": "¿Qué ciclo ya cumplió su etapa y pide cerrarse con honestidad?",
        "sources": ["VAL-175", "GEO-2019", "SAS-1985", "GRE-1976"],
    },
    {
        "number": 9,
        "name": "Casa IX · Horizonte y Sabiduría",
        "area": "Estudios superiores, viajes largos, filosofía, ética y visión del mundo",
        "plain_meaning": "Representa la búsqueda de sentido amplio: cómo construyes tus creencias, qué te inspira a viajar o enseñar y cómo expandes tu mirada.",
        "extended_meaning": (
            "En la antigüedad era el «Lugar del Dios» y gozo del Sol (Valens, George), dedicado a los viajes "
            "lejanos, la filosofía, la enseñanza superior y las preguntas trascendentes. Howard Sasportas (1985) "
            "subraya que mientras la Casa III reúne hechos del entorno cercano, la Casa IX busca el mapa grande: "
            "por qué crees lo que crees, cómo te transforman otras culturas y cómo compartes lo que aprendes "
            "mediante la docencia, la publicación o la reflexión ética."
        ),
        "reflection": "¿Qué idea, libro o experiencia ampliaría hoy tu manera de ver la vida?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 10,
        "name": "Casa X · Vocación y Lugar en el Mundo",
        "area": "Carrera, reputación pública, legado y dirección profesional",
        "plain_meaning": "Vinculada al Medio Cielo (MC), muestra cómo deseas contribuir públicamente y qué tipo de huella o profesión te representa.",
        "extended_meaning": (
            "Conocida en los textos antiguos como Praxis («acción pública», Valens, Doroteo, George), la Casa X "
            "corona la parte más alta de la carta y describe aquello que la sociedad ve de tu recorrido: oficio, "
            "vocación, responsabilidad social y reputación construida con el tiempo. Sasportas aclara que no se "
            "reduce a un puesto laboral: refleja la contribución visible con la que sientes que tu vida aporta "
            "algo valioso a la comunidad."
        ),
        "reflection": "¿Por qué aporte concreto te gustaría que te reconozcan con los años?",
        "sources": ["VAL-175", "DOR-075", "BREN-2017", "GEO-2019", "SAS-1985", "RUD-1936"],
    },
    {
        "number": 11,
        "name": "Casa XI · Comunidad y Proyectos Futuros",
        "area": "Amistades, redes, causas colectivas y aspiraciones",
        "plain_meaning": "Habla de los grupos en los que encuentras afinidad, los amigos elegidos y los proyectos con mirada hacia el futuro.",
        "extended_meaning": (
            "Llamada «Buen Espíritu» y gozo de Júpiter en la astrología helenística (Valens, Demetra George), la "
            "Casa XI representa a los aliados, mentores, amistades leales y esperanzas que sostienen tus metas. "
            "Sasportas (1985) la describe como el puente entre tu individualidad y la tribu elegida: los clubes, "
            "comunidades profesionales, causas cívicas y amigos con quienes compartes un horizonte común de futuro."
        ),
        "reflection": "¿Con qué comunidad o amistades sientes que tus ideas crecen mejor?",
        "sources": ["VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "number": 12,
        "name": "Casa XII · Retiro y Mundo Interior",
        "area": "Descanso profundo, inconsciente, contemplación y procesos ocultos",
        "plain_meaning": "Es el espacio del silencio, los sueños, la compasión silenciosa y los patrones inconscientes que piden pausa para hacerse visibles.",
        "extended_meaning": (
            "Aunque la tradición antigua la asoció con el retiro obligado y lo que escapa al control consciente "
            "(Valens, Demetra George), la psicología contemporánea (Sasportas, Greene) le devolvió toda su "
            "riqueza humana: es el santuario del descanso reparador, el arte introspectivo, los sueños nocturnos "
            "y el servicio desinteresado. Quienes tienen planetas aquí suelen necesitar espacios regulares de "
            "quietud para recargar energía y distinguir sus propias emociones del ruido colectivo."
        ),
        "reflection": "¿Qué necesitas soltar o descansar para escuchar con claridad tu propia voz?",
        "sources": ["VAL-175", "GEO-2019", "SAS-1985", "GRE-1976"],
    },
]

ASPECTS_META: dict[str, dict] = {
    "Conjunción": {
        "angle": 0,
        "orb": 8.0,
        "glyph": "☌",
        "nature": "Fusión / Énfasis",
        "tone": "neutral",
        "plain_meaning": (
            "Dos planetas ocupan casi el mismo punto del cielo (0°). Sus energías se mezclan e intensifican "
            "mutuamente: cuando se activa uno, se despierta también el otro."
        ),
        "extended_meaning": (
            "En la tradición clásica (Ptolomeo, Al-Biruni, Demetra George), la conjunción no se clasificaba "
            "estrictamente como un «aspecto» de visión a distancia sino como una unión corporal (synodos), el "
            "vínculo más potente del mapa. Al compartir signo y grado, ambos planetas actúan entrelazados: su "
            "resultado es neutro en principio y depende de cómo aprendas a coordinar las dos funciones sin que "
            "una eclipse a la otra."
        ),
        "example": (
            "Por ejemplo, una conjunción Luna–Mercurio une sentir y hablar: en el día a día sueles comprender "
            "tus emociones mejor cuando las escribes o las conversas con alguien de confianza."
        ),
        "advice": "Observa cómo estas dos facetas actúan juntas como un solo equipo en tu vida.",
        "sources": ["PTO-150", "BIR-1029", "GEO-2019", "HAN-1976"],
    },
    "Sextil": {
        "angle": 60,
        "orb": 5.0,
        "glyph": "⚹",
        "nature": "Oportunidad / Cooperación",
        "tone": "harmonic",
        "plain_meaning": (
            "Separación de 60° (dos signos de distancia, elementos compatibles). Indica facilidad de "
            "diálogo y talento disponible que florece cuando decides ponerlo en práctica."
        ),
        "extended_meaning": (
            "El sextil conecta normalmente signos de elementos afines —Fuego con Aire, o Tierra con Agua— y "
            "Ptolomeo lo comparó con la afinidad amable de Venus. A diferencia del trígono, que fluye casi en "
            "piloto automático, autores contemporáneos como Robert Hand y Bernadette Brady describen el sextil "
            "como una semilla fértil o una invitación abierta: da frutos excelentes en cuanto pones un poco de "
            "iniciativa consciente."
        ),
        "example": (
            "Por ejemplo, Venus en Tauro en sextil a Saturno en Piscis facilita construir vínculos estables y "
            "oficios artísticos constantes cuando decides dedicarles tiempo regular."
        ),
        "advice": "Es una puerta abierta: requiere una pequeña iniciativa tuya para dar fruto.",
        "sources": ["PTO-150", "LIL-1647", "GEO-2019", "BRA-1992"],
    },
    "Cuadratura": {
        "angle": 90,
        "orb": 7.0,
        "glyph": "□",
        "nature": "Tensión creativa / Impulso",
        "tone": "dynamic",
        "plain_meaning": (
            "Separación de 90° (ángulo recto). Dos necesidades legítimas tiran en direcciones distintas, "
            "generando fricción que empuja a actuar, crecer y buscar soluciones nuevas."
        ),
        "extended_meaning": (
            "Tradicionalmente asociada a la energía incisiva de Marte (Ptolomeo, Lilly), la cuadratura conecta "
            "signos de la misma modalidad pero elementos que no se entienden de entrada (por ejemplo, Aries y "
            "Cáncer). Lejos de ser una condena, la astrología psicológica (Hand, Greene, Brady) observa que las "
            "cuadraturas son el gran motor de logro en muchas cartas: la incomodidad productiva evita el "
            "conformismo y desarrolla carácter, oficio y soluciones creativas."
        ),
        "example": (
            "Por ejemplo, Sol en Aries en cuadratura a Saturno en Capricornio combina ganas de lanzarse rápido "
            "con respeto por hacerlo impecable: al madurar, esa fricción se traduce en liderazgo con disciplina."
        ),
        "advice": "En lugar de elegir un extremo y reprimir el otro, busca un acuerdo creativo entre ambos impulsos.",
        "sources": ["PTO-150", "LIL-1647", "HAN-1976", "GRE-1976", "BRA-1992"],
    },
    "Trígono": {
        "angle": 120,
        "orb": 7.0,
        "glyph": "△",
        "nature": "Fluidez / Armonía",
        "tone": "harmonic",
        "plain_meaning": (
            "Separación de 120° (generalmente entre signos del mismo elemento). Las dos funciones se "
            "entienden sin esfuerzo y generan facilidad natural o respaldo."
        ),
        "extended_meaning": (
            "Ptolomeo y Al-Biruni consideraron el trígono el aspecto más armonioso por unir signos que comparten "
            "elemento (Fuego con Fuego, Tierra con Tierra, Aire con Aire o Agua con Agua), comparándolo con la "
            "amplitud de Júpiter. En lectura psicológica (Arroyo, Hand) representa talentos que salen casi sin "
            "fricción; su único matiz es que lo que resulta demasiado cómodo puede quedarse sin entrenar si no "
            "le propones metas estimulantes."
        ),
        "example": (
            "Por ejemplo, Mercurio en Géminis en trígono a Júpiter en Acuario facilita explicar temas complejos "
            "con claridad contagiosa, disfrutar el aprendizaje y conectar ideas originales con naturalidad."
        ),
        "advice": "Aprovéchalo conscientemente: lo que nos sale fácil a veces se da por sentado y merece cultivarse.",
        "sources": ["PTO-150", "BIR-1029", "ARR-1975", "HAN-1976"],
    },
    "Oposición": {
        "angle": 180,
        "orb": 8.0,
        "glyph": "☍",
        "nature": "Polaridad / Equilibrio",
        "tone": "dynamic",
        "plain_meaning": (
            "Separación de 180° (signos opuestos en el círculo). Invita a integrar dos polos complementarios — "
            "a menudo haciéndose visible a través de vínculos o situaciones externas que actúan como espejo."
        ),
        "extended_meaning": (
            "Al situarse frente a frente a 180°, dos planetas se miran con máxima visibilidad (exactamente como "
            "el Sol y la Luna durante la Luna Llena). Mientras la tradición antigua subrayaba su tensión de "
            "polaridad (Ptolomeo, Lilly), Dane Rudhyar y Robert Hand la leen como el aspecto de la conciencia "
            "relacional: aprender a sostener ambos extremos en equilibrio sin proyectar uno de ellos únicamente "
            "en los demás."
        ),
        "example": (
            "Por ejemplo, Venus en Leo en oposición a Saturno en Acuario puede oscilar entre buscar afecto "
            "expresivo y proteger la independencia; bien integrada, crea relaciones a la vez cálidas y leales."
        ),
        "advice": "Busca el punto medio consciente en lugar de oscilar de un extremo al otro.",
        "sources": ["PTO-150", "LIL-1647", "HAN-1976", "RUD-1936", "BRA-1992"],
    },
}

# Dignidades esenciales clásicas (Claudio Ptolomeo, Tetrabiblos I.17-19; William Lilly, 1647)
ESSENTIAL_DIGNITIES: dict[str, dict[str, list[str]]] = {
    "Sol": {"domicilio": ["Leo"], "exaltacion": ["Aries"], "detrimento": ["Acuario"], "caida": ["Libra"]},
    "Luna": {"domicilio": ["Cáncer"], "exaltacion": ["Tauro"], "detrimento": ["Capricornio"], "caida": ["Escorpio"]},
    "Mercurio": {"domicilio": ["Géminis", "Virgo"], "exaltacion": ["Virgo"], "detrimento": ["Sagitario", "Piscis"], "caida": ["Piscis"]},
    "Venus": {"domicilio": ["Tauro", "Libra"], "exaltacion": ["Piscis"], "detrimento": ["Escorpio", "Aries"], "caida": ["Virgo"]},
    "Marte": {"domicilio": ["Aries", "Escorpio"], "exaltacion": ["Capricornio"], "detrimento": ["Libra", "Tauro"], "caida": ["Cáncer"]},
    "Júpiter": {"domicilio": ["Sagitario", "Piscis"], "exaltacion": ["Cáncer"], "detrimento": ["Géminis", "Virgo"], "caida": ["Capricornio"]},
    "Saturno": {"domicilio": ["Capricornio", "Acuario"], "exaltacion": ["Libra"], "detrimento": ["Cáncer", "Leo"], "caida": ["Aries"]},
}

DIGNITY_EXPLANATIONS: dict[str, str] = {
    "Domicilio": "En la tradición clásica, el planeta está 'en su propia casa': dispone de recursos directos y expresa su naturaleza con claridad.",
    "Exaltación": "El planeta actúa como 'invitado de honor': su función se eleva y destaca con fuerza notable.",
    "Detrimento": "El planeta está en el signo opuesto a su domicilio: no es 'malo', sino que trabaja con herramientas menos convencionales y suele desarrollar originalidad.",
    "Caída": "Posición opuesta a la exaltación: invita a un aprendizaje más consciente y matizado, evitando excesos.",
    "Peregrino": "Sin dignidad ni debilidad esencial clásica: su expresión depende sobre todo de la casa y los aspectos que forma.",
}

ELEMENTS_META: dict[str, dict] = {
    "Fuego": {
        "description": "Impulso vital, entusiasmo, creatividad espontánea y confianza en la acción.",
        "excess": "Gran iniciativa y calidez; conviene equilibrar con pausas prácticas y escucha paciente.",
        "low": "Puede requerir fomentar conscientemente el disfrute, el movimiento físico y la confianza en arrancar.",
        "sources": ["PTO-150", "ARR-1975"],
    },
    "Tierra": {
        "description": "Practicidad, paciencia, relación con el cuerpo, los sentidos y la materialización concreta.",
        "excess": "Alta capacidad de sostener y concretar; cuidar no caer en rutinas rígidas.",
        "low": "Conviene apoyarse en hábitos simples, descanso corporal y agendas realistas para bajar ideas a tierra.",
        "sources": ["PTO-150", "ARR-1975"],
    },
    "Aire": {
        "description": "Pensamiento conceptual, comunicación, curiosidad social y capacidad de perspectiva objetiva.",
        "excess": "Mente ágil y sociable; conviene descansar del sobreanálisis conectando con el cuerpo y el sentir.",
        "low": "Puede beneficiarse de escribir para ordenar ideas y conversar para tomar distancia objetiva.",
        "sources": ["PTO-150", "ARR-1975"],
    },
    "Agua": {
        "description": "Sensibilidad emocional, empatía, intuición profunda, memoria afectiva e imaginación.",
        "excess": "Gran riqueza afectiva e intuitiva; cuidar límites claros para no absorber climas ajenos.",
        "low": "Conviene reservar espacios sin prisa para registrar emociones y descansar sin productividad.",
        "sources": ["PTO-150", "ARR-1975"],
    },
}

MODALITIES_META: dict[str, dict] = {
    "Cardinal": {
        "description": "Inicia las estaciones (Aries, Cáncer, Libra, Capricornio): empuje para abrir etapas, liderar y proponer cambios.",
        "sources": ["PTO-150", "ARR-1975"],
    },
    "Fijo": {
        "description": "Consolida las estaciones (Tauro, Leo, Escorpio, Acuario): constancia, foco profundo y fidelidad a lo construido.",
        "sources": ["PTO-150", "ARR-1975"],
    },
    "Mutable": {
        "description": "Transiciona entre estaciones (Géminis, Virgo, Sagitario, Piscis): adaptabilidad, flexibilidad y síntesis.",
        "sources": ["PTO-150", "ARR-1975"],
    },
}

GLOSSARY: list[dict] = [
    {
        "slug": "carta-natal",
        "term": "Carta Natal (o Carta Astral)",
        "category": "Fundamentos",
        "definition": (
            "Es un mapa geométrico del cielo visto desde el lugar y el minuto exacto de tu nacimiento. "
            "No predice hechos inevitables: en el enfoque moderno y humanista sirve como lenguaje simbólico "
            "de autoconocimiento."
        ),
        "deep_explanation": (
            "Desde el punto de vista astronómico verificable (Swiss Ephemeris / IAU-NASA), una carta natal "
            "es una proyección en dos dimensiones de las posiciones reales que ocupaban el Sol, la Luna y los "
            "planetas sobre el plano de la eclíptica vistos desde las coordenadas geográficas y la hora exacta "
            "en que naciste. No hay nada misterioso en el cálculo: son matemáticas puras de mecánica orbital "
            "calibradas contra las efemérides del Jet Propulsion Laboratory de la NASA.\n\n"
            "Lo que pertenece a la tradición cultural y psicológica es la lectura simbólica de ese mapa. "
            "Mientras la antigüedad helenística (Doroteo de Sidón, Ptolomeo, Vettius Valens) leía la carta "
            "para describir temperamento y etapas de vida, la astrología humanista inaugurada por Dane Rudhyar "
            "(1936) y continuada por Stephen Arroyo y Howard Sasportas propuso entenderla como una «semilla "
            "de potencialidades»: un vocabulario de arquetipos que te ayuda a observar tus inclinaciones, "
            "necesidades afectivas y talentos sin dictarte jamás un destino cerrado.\n\n"
            "Para leerla sin abrumarte conviene empezar por «Los Tres Grandes» (Sol, Luna y Ascendente), "
            "observar luego el balance de los cuatro elementos y revisar los aspectos más exactos. Como "
            "recordaba Johannes Kepler en 1610, el cielo nunca anula la libertad ni el criterio propio."
        ),
        "concrete_example": (
            "Piensa en tu carta natal como el plano de una casa o el reparto de una obra de teatro: los "
            "planetas son los personajes (qué), los signos muestran su estilo (cómo) y las casas indican la "
            "habitación de tu vida donde actúan (dónde). Tú sigues siendo el director que decide cómo vivirla."
        ),
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "KEP-1609", "RUD-1936", "ARR-1975"],
    },
    {
        "slug": "ecliptica",
        "term": "Eclíptica, Equinoccios y Longitud Eclíptica",
        "category": "Astronomía",
        "definition": (
            "La eclíptica es la trayectoria aparente del Sol alrededor de la Tierra a lo largo del año "
            "(en realidad, el plano de la órbita terrestre). Se divide en 360° de longitud eclíptica; cada "
            "signo ocupa exactamente 30° a partir del equinoccio de marzo."
        ),
        "deep_explanation": (
            "Hecho astronómico (IAU/NASA): la Tierra gira alrededor del Sol con su eje inclinado unos 23,44° "
            "respecto al plano de su órbita. Esa inclinación hace que, visto desde nuestro planeta, el Sol "
            "parezca subir y bajar en el cielo a lo largo del año produciendo las estaciones. La línea que "
            "dibuja ese recorrido aparente se llama eclíptica —precisamente porque solo cerca de ella ocurren "
            "los eclipses—, y como todos los planetas orbitan casi en el mismo plano, también los vemos "
            "desplazarse por esa franja.\n\n"
            "Los dos momentos del año en que el Sol cruza el ecuador celeste (equinoccios de marzo y "
            "septiembre) y los dos puntos de máxima declinación (solsticios de junio y diciembre) dividen "
            "la eclíptica en cuatro cuadrantes exactos de 90°. Al dividir cada estación en tres tramos de "
            "30° obtenemos los 12 signos del zodíaco tropical (12 × 30° = 360°): por eso el punto 0° de "
            "Aries corresponde siempre al equinoccio de marzo.\n\n"
            "Cuando en tu carta natal lees «Venus a 14°20' de Tauro», estás viendo una coordenada geométrica "
            "real: significa que Venus estaba a 44°20' de longitud eclíptica contados desde el equinoccio de "
            "marzo (30° de Aries + 14°20' de Tauro)."
        ),
        "concrete_example": (
            "Imagina un reloj circular de 360° alrededor del horizonte del cielo. Si el Sol está a 15° de "
            "Cáncer, significa que han pasado unos 15 días desde el solsticio de junio y que su coordenada "
            "exacta sobre la eclíptica es 105° (90° + 15°)."
        ),
        "video": {
            "youtube_id": "OFXHuiM90wI",
            "title": "¿Qué es un Equinoccio? Inclinación axial y estaciones",
            "url": "https://www.youtube.com/watch?v=OFXHuiM90wI",
            "summary": "Muestra cómo la inclinación de 23,5° del eje terrestre origina los equinoccios y la eclíptica sobre la que se miden los 360° del zodíaco.",
        },
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "BIR-1029"],
    },
    {
        "slug": "tropical-sidereo",
        "term": "Zodíaco Tropical vs. Sidéreo y Precesión",
        "category": "Escuelas",
        "definition": (
            "La astrología occidental usa el zodíaco tropical, anclado en los equinoccios (0° Aries = equinoccio "
            "de marzo). La astrología védica (Jyotish) usa el zodíaco sidéreo, alineado con las constelaciones "
            "fijas. Por la precesión de los equinoccios hoy hay ~24° de diferencia (Ayanamsa)."
        ),
        "deep_explanation": (
            "Hecho astronómico (IAU/NASA): la Tierra no gira sobre un eje perfectamente fijo; como una peonza "
            "que cabecea despacio, su eje describe un cono completo aproximadamente cada 25.772 años. Este "
            "fenómeno, descubierto por Hiparco de Nicea en el siglo II a. C., se llama precesión de los "
            "equinoccios y hace que el punto del equinoccio de marzo se desplace lentamente hacia atrás "
            "(~1° cada 72 años) frente al telón de las estrellas lejanas.\n\n"
            "Por eso hoy existen dos sistemas de coordenadas igual de válidos astronómicamente, pero con "
            "distinto punto cero. La astrología occidental (sistematizada por Claudio Ptolomeo en el s. II d. C.) "
            "eligió el zodíaco tropical: mantiene 0° de Aries anclado siempre al equinoccio de marzo, de modo "
            "que los signos miden el ritmo estacional Tierra–Sol y no dependen de las constelaciones de fondo. "
            "La astrología védica o Jyotish (Brihat Parashara Hora Shastra) eligió el zodíaco sidéreo: resta "
            "ese desfase acumulado —llamado Ayanamsa, hoy de unos 24°13' en el estándar Lahiri— para alinearse "
            "con las estrellas fijas.\n\n"
            "Esto explica una duda muy frecuente entre principiantes: si el zodíaco tropical «está mal» porque "
            "las constelaciones se movieron o por Ofiuco. La respuesta es no: el zodíaco tropical nunca fue un "
            "catálogo de constelaciones desiguales, sino una división matemática de 12 sectores iguales de 30° "
            "anclada a los equinoccios y solsticios."
        ),
        "concrete_example": (
            "Si naciste con el Sol a 10° de Leo en el calendario occidental tropical, al restar ~24° de "
            "Ayanamsa Lahiri obtendrás un Sol sidéreo en ~16° de Cáncer en astrología védica. El Sol físico "
            "en el cielo es exactamente el mismo: solo cambió la regla de medición (estaciones vs. estrellas)."
        ),
        "video": {
            "youtube_id": "OWC9ZJkHI54",
            "title": "Precesión de los Equinoccios explicada",
            "url": "https://www.youtube.com/watch?v=OWC9ZJkHI54",
            "summary": "Explica el movimiento cónico del eje terrestre (~25.772 años) que separa lentamente los signos estacionales de las constelaciones fijas.",
        },
        "sources": ["SWISS", "IAU-NASA", "PTO-150", "BPHS", "BREN-2017"],
    },
    {
        "slug": "historia-zodiaco",
        "term": "Origen Histórico del Zodíaco",
        "category": "Historia",
        "definition": (
            "El zodíaco de 12 signos de exactamente 30° nació en la astronomía matemática babilónica (s. V a. C.) "
            "como sistema de coordenadas celestes y fue sintetizado con la geometría griega y la tradición "
            "egipcia durante el periodo helenístico."
        ),
        "deep_explanation": (
            "Según la investigación histórica contemporánea (Chris Brennan, Demetra George), los astrónomos "
            "babilonios observaron durante siglos los eclipses y los ciclos planetarios sobre tablillas de "
            "arcilla. Hacia el siglo V a. C. simplificaron las constelaciones reales —que tienen tamaños muy "
            "desiguales en el cielo— creando una cinta matemática uniforme de 12 segmentos exactos de 30° "
            "(360° en total) para calcular efemérides con precisión aritmética.\n\n"
            "Tras las campañas de Alejandro Magno, esa astronomía mesopotámica se encontró en la Alejandría "
            "helenística con la filosofía natural griega (los cuatro elementos) y los decanatos egipcios. Allí "
            "nació la astrología horoscópica natal —con Ascendente y doce casas— documentada por autores como "
            "Doroteo de Sidón (s. I d. C.), Claudio Ptolomeo (s. II d. C.) y Vettius Valens (s. II d. C.). "
            "Hiparco descubrió la precesión de los equinoccios, y Ptolomeo fijó el marco tropical que luego "
            "estudiarían grandes astrónomos medievales como Abu Rayhan al-Biruni (1029) y eruditos del "
            "Renacimiento como William Lilly y Johannes Kepler.\n\n"
            "Conocer esta historia ayuda a mirar la astrología sin misticismos oscuros: durante milenios "
            "astronomía y astrología compartieron instrumentos, tablas y cálculos hasta que la ciencia moderna "
            "separó la física orbital de la interpretación simbólica."
        ),
        "concrete_example": (
            "En el cielo real, la constelación de Virgo abarca más de 44° mientras Escorpio apenas ocupa 7° "
            "sobre la eclíptica; sin embargo, desde Babilonia todos los signos zodiacales miden exactamente "
            "30° porque nacieron como un sistema geométrico regular de medición."
        ),
        "video": {
            "youtube_id": "JwmOSFD1L10",
            "title": "Historia del Zodíaco: Babilonia, Grecia e Hiparco",
            "url": "https://www.youtube.com/watch?v=JwmOSFD1L10",
            "summary": "Recorrido histórico sobre cómo Babilonia y Grecia distinguieron el zodíaco sidéreo del tropical.",
        },
        "sources": ["BREN-2017", "GEO-2019", "DOR-075", "PTO-150", "BIR-1029"],
    },
    {
        "slug": "ascendente",
        "term": "Ascendente (ASC) y Los Tres Grandes",
        "category": "Ángulos y Casas",
        "definition": (
            "El Ascendente es el grado exacto del zodíaco que asomaba por el horizonte este en el instante "
            "y lugar de tu nacimiento. Junto al Sol y la Luna forma «Los Tres Grandes», la puerta de entrada "
            "más clara para leer una carta natal."
        ),
        "deep_explanation": (
            "Astronómicamente (Swiss Ephemeris / IAU-NASA), como la Tierra rota 360° sobre su eje cada 24 "
            "horas, los doce signos zodiacales desfilan completos por el horizonte este cada día, cambiando "
            "de signo aproximadamente cada dos horas. Por ese motivo, dos personas nacidas el mismo día pero "
            "una a las 8:00 y otra a las 14:00 tendrán casi los mismos planetas en los mismos signos, pero un "
            "Ascendente y una distribución de casas completamente distintos.\n\n"
            "En la antigüedad helenística (Valens, Doroteo, Demetra George), el Ascendente recibía el nombre "
            "de Horoskopos («el que observa la hora») y era el timón de toda la carta: marca el inicio de la "
            "Casa I y designa al planeta «regente del Ascendente», considerado el piloto simbólico del mapa. "
            "En astrología psicológica (Rudhyar, Sasportas, Arroyo), simboliza tu manera instintiva de entrar "
            "en lo nuevo, el filtro a través del cual percibes el mundo y la primera energía que proyectas.\n\n"
            "Combinado con el Sol (propósito consciente) y la Luna (mundo emocional íntimo), forma «Los Tres "
            "Grandes»: una síntesis humana que explica por qué casi nadie encaja al 100% en un horóscopo "
            "escrito solo para su signo solar."
        ),
        "concrete_example": (
            "Alguien con Sol en Piscis, Luna en Tauro y Ascendente en Aries puede parecer directo y emprendedor "
            "en la primera reunión (Aries), necesitar calma y buena comida para recargar pilas en casa (Tauro) "
            "y encontrar su sentido profundo en la música o la empatía creativa (Piscis)."
        ),
        "sources": ["SWISS", "VAL-175", "DOR-075", "BREN-2017", "GEO-2019", "SAS-1985", "RUD-1936"],
    },
    {
        "slug": "medio-cielo",
        "term": "Medio Cielo (MC)",
        "category": "Ángulos y Casas",
        "definition": (
            "Es el punto más elevado de la eclíptica sobre el meridiano local en el momento de nacer. "
            "En la interpretación tradicional y psicológica simboliza la vocación, la visibilidad pública "
            "y la contribución que construyes en el mundo."
        ),
        "deep_explanation": (
            "Hecho astronómico (Swiss Ephemeris): mientras el Ascendente es la intersección de la eclíptica "
            "con el horizonte este, el Medio Cielo (Medium Coeli, MC) es la intersección de la eclíptica con "
            "el meridiano superior del lugar de nacimiento —la línea imaginaria que cruza el cielo de norte a "
            "sur pasando justo sobre tu cabeza—. Su punto diametralmente opuesto (a 180°) es el Fondo del "
            "Cielo (Imum Coeli, IC), asociado al hogar y las raíces.\n\n"
            "En la tradición clásica (Valens, Lilly, Demetra George), el Medio Cielo señala la praxis: las "
            "acciones visibles ante la comunidad, la reputación y los oficios en los que destacamos. Howard "
            "Sasportas (1985) subraya un matiz esencial: el MC no describe necesariamente un título de "
            "currículum fijo, sino las cualidades que aspiras a desarrollar públicamente a lo largo de la vida. "
            "Nota técnica importante: en Casas Placidus el MC coincide siempre con la cúspide de la Casa X, "
            "mientras que en Casas de Signos Enteros el MC puede caer en la Casa IX, X u XI."
        ),
        "concrete_example": (
            "Un Medio Cielo en Géminis no obliga a ser periodista, pero suele reflejar vocaciones donde "
            "brillan la comunicación, la docencia, la escritura, los idiomas o conectar personas e ideas en "
            "cualquier industria."
        ),
        "sources": ["SWISS", "VAL-175", "LIL-1647", "GEO-2019", "SAS-1985"],
    },
    {
        "slug": "casas",
        "term": "Casas Astrológicas (Signos Enteros vs. Placidus)",
        "category": "Ángulos y Casas",
        "definition": (
            "Dividen la carta en 12 escenarios concretos de la vida cotidiana (identidad, recursos, hogar, "
            "vínculos, vocación, amistades…). En Signos Enteros cada signo equivale a una casa completa; en "
            "Placidus los tamaños varían según la hora y la latitud."
        ),
        "deep_explanation": (
            "Si los signos describen el «cómo» (estilo) y los planetas el «qué» (función psicológica), las "
            "doce casas responden al «dónde»: en qué ámbito práctico de tu vida cotidiana tiende a concentrarse "
            "esa energía (Howard Sasportas, 1985). Las casas nacen de la rotación diaria de la Tierra sobre su "
            "eje y por eso requieren tu hora y lugar de nacimiento.\n\n"
            "Existen dos grandes familias históricas para trazarlas, y AstroLab Open te permite alternar entre "
            "ambas con transparencia. Las Casas de Signos Enteros (Whole Sign) fueron el estándar original de "
            "la astrología helenística (Doroteo, Valens, Chris Brennan, Demetra George): el signo entero donde "
            "cae el Ascendente es la Casa I, el signo siguiente es la Casa II y así sucesivamente —un sistema "
            "sencillo, elegante y estable en cualquier latitud del planeta.\n\n"
            "Las Casas Placidus (popularizadas desde el siglo XVII y muy usadas en la astrología psicológica "
            "moderna) dividen el tiempo que tarda un grado en recorrer el cielo desde el horizonte hasta el "
            "meridiano. Su ventaja es alinear exactamente los cuatro ángulos (ASC, IC, DSC, MC) con las "
            "cúspides de las casas I, IV, VII y X, aunque en latitudes muy cercanas a los polos las casas se "
            "vuelven desiguales o interceptadas."
        ),
        "concrete_example": (
            "Imagina que tienes a Venus en Escorpio. En Casa II puede expresarse valorando la independencia "
            "financiera y el buen diseño duradero; en Casa VII se enfoca en vínculos de pareja intensos y "
            "leales; en Casa X puede reflejar una vocación creativa, terapéutica o estética visible al público."
        ),
        "sources": ["VAL-175", "DOR-075", "LIL-1647", "BREN-2017", "GEO-2019", "SAS-1985"],
    },
    {
        "slug": "aspectos",
        "term": "Aspectos Planetarios",
        "category": "Interpretación",
        "definition": (
            "Un aspecto es un ángulo geométrico significativo formado entre dos planetas sobre la eclíptica "
            "(0° conjunción, 60° sextil, 90° cuadratura, 120° trígono y 180° oposición). Muestra cómo "
            "dialogan dos partes distintas de tu personalidad."
        ),
        "deep_explanation": (
            "Astronómicamente, un aspecto es simplemente la diferencia angular entre las longitudes eclípticas "
            "de dos cuerpos celestes. La palabra proviene del latín aspicere («mirarse»): ya Claudio Ptolomeo "
            "(s. II d. C.) y Abu Rayhan al-Biruni (1029) sistematizaron los cinco ángulos mayores (llamados "
            "aspectos ptolemaicos) basándose en la geometría de polígonos regulares inscritos en el círculo.\n\n"
            "En la lectura moderna y humanista (Robert Hand, Liz Greene, Dane Rudhyar), se abandonó la vieja "
            "etiqueta simplista de aspectos «buenos» y «malos». Los aspectos fluidos (trígono de 120° y sextil "
            "de 60°) indican afinidad natural y facilidad de cooperación entre dos funciones; los aspectos "
            "dinámicos (cuadratura de 90° y oposición de 180°) señalan polaridades o fricciones creativas que "
            "generan movimiento, autoconocimiento y logros concretos; la conjunción (0°) fusiona ambos impulsos.\n\n"
            "De hecho, muchas personas muy creativas o tenaces tienen varias cuadraturas u oposiciones: la "
            "tensión interna funciona como el arco de un violín que produce música cuando se aprende a templar."
        ),
        "concrete_example": (
            "Si tu Luna está en cuadratura (90°) a tu Marte, es probable que cuando te sientes herido "
            "reacciones al instante con calor defensivo; al reconocer esa dinámica, puedes canalizar esa misma "
            "energía en defender tus límites con claridad y sin explotar."
        ),
        "sources": ["PTO-150", "BIR-1029", "LIL-1647", "HAN-1976", "GRE-1976", "RUD-1936"],
    },
    {
        "slug": "orbe",
        "term": "Orbe y Aspectos Aplicativos vs. Separativos",
        "category": "Interpretación",
        "definition": (
            "El orbe es el margen de tolerancia en grados alrededor de un aspecto exacto (por ejemplo, una "
            "cuadratura de 90° con orbe 2° ocurre a 88° o 92°). Cuanto menor es el orbe, más nítida e "
            "intensa suele leerse la relación."
        ),
        "deep_explanation": (
            "En el cielo real es rarísimo que dos planetas formen un ángulo de exactamente 90,00° al segundo "
            "de arco. Por eso, desde Al-Biruni (1029) y William Lilly (1647) hasta Robert Hand y Bernadette "
            "Brady, la astrología define un «orbe» o banda de influencia: por ejemplo, en AstroLab Open usamos "
            "orbes de hasta 8° para conjunción y oposición, 7° para trígono y cuadratura, y 5° para sextil "
            "(y orbes mucho más estrechos, de 1° a 2°, para tránsitos diarios).\n\n"
            "Una regla práctica esencial para no especialistas: prioriza siempre los aspectos con orbe pequeño "
            "(menores de 2° o 3°). Un aspecto de 0,4° de orbe suele sentirse con mucha más claridad en la "
            "experiencia cotidiana que uno de 7,5° que apenas roza el límite.\n\n"
            "Además, la tradición distingue entre aspectos aplicativos (el planeta más rápido se está acercando "
            "al ángulo exacto, energía que cobra fuerza creciente) y separativos (ya pasó el punto exacto y "
            "se aleja, energía más asimilada o en fase de integración)."
        ),
        "concrete_example": (
            "Si tu Sol está a 10° de Tauro y Saturno está a 11° de Leo, forman una cuadratura de 91° —es decir, "
            "un orbe muy estrecho de apenas 1°. En cambio, si Saturno estuviera a 18° de Leo (98°, orbe 8°), "
            "quedaría fuera del margen habitual y casi no tendría peso."
        ),
        "sources": ["BIR-1029", "LIL-1647", "GEO-2019", "HAN-1976", "BRA-1992"],
    },
    {
        "slug": "retrogrado",
        "term": "Planeta Retrógrado (℞)",
        "category": "Astronomía",
        "definition": (
            "Efecto óptico normal de perspectiva cuando la Tierra y otro planeta se adelantan en sus órbitas "
            "y este parece retroceder brevemente contra el fondo del cielo. Ningún planeta gira realmente "
            "hacia atrás; simbólicamente invita a revisar o procesar hacia adentro."
        ),
        "deep_explanation": (
            "Hecho astronómico verificable (IAU/NASA; Johannes Kepler, Astronomia Nova, 1609): todos los "
            "planetas orbitan alrededor del Sol siempre en el mismo sentido y nunca frenan ni dan marcha atrás. "
            "El movimiento retrógrado aparente ocurre por pura geometría orbital: cuando la Tierra (más rápida "
            "en su órbita interior) adelanta a un planeta exterior como Marte, Júpiter, Saturno, Urano, "
            "Neptuno o Plutón —o cuando Mercurio y Venus nos adelantan por dentro—, nuestra línea de visión "
            "proyecta un bucle temporal hacia atrás en el cielo, exactamente igual que un coche lento parece "
            "retroceder cuando lo rebasas en la autopista. (Puedes ver también la explicación científica sobre "
            "Mercurio retrógrado en https://www.youtube.com/watch?v=8CPNUUISJe4.)\n\n"
            "Diferencia clave entre carta natal y tránsito (Robert Hand, Bernadette Brady, Demetra George): "
            "ver el símbolo ℞ junto a un planeta en tu carta natal NO significa un defecto ni mala suerte. "
            "De hecho, Júpiter retrograda ~4 meses al año (~30% de la población nace con Júpiter ℞) y "
            "Saturno, Urano, Neptuno y Plutón pasan entre 4,5 y 6 meses al año retrógrados (~36% a ~45% de "
            "las personas). En lectura psicológica natal, un planeta retrógrado sugiere que esa función se "
            "vive con un ritmo más reflexivo, introspectivo y autónomo —gestando criterios propios hacia "
            "adentro antes de expresarlos afuera.\n\n"
            "En cambio, un tránsito retrógrado actual (como las tres semanas de Mercurio ℞ tres veces al año) "
            "es un periodo pasajero que la tradición simbólica aprovecha como recordatorio útil de pausar, "
            "releer acuerdos, respaldar archivos y revisar pendientes sin atribuirle supersticiones fatalistas "
            "(como ya criticaba Kepler en Tertius Interveniens, 1610)."
        ),
        "concrete_example": (
            "Nacer con Júpiter retrógrado (~30% de la gente) suele describir a alguien que construye su propia "
            "filosofía de vida leyendo y reflexionando en calma en vez de seguir dogmas externos. Vivir un "
            "tránsito de Mercurio retrógrado, en cambio, es simplemente un recordatorio de 21 días para leer "
            "dos veces un correo importante antes de enviarlo."
        ),
        "video": {
            "youtube_id": "2ehlcnL9X1g",
            "title": "Movimiento retrógrado aparente de los planetas (animación orbital)",
            "url": "https://www.youtube.com/watch?v=2ehlcnL9X1g",
            "summary": "Muestra con animación geométrica cómo el adelantamiento orbital de la Tierra produce el bucle aparente tanto en planetas exteriores como interiores.",
        },
        "extra_videos": [
            {
                "youtube_id": "8CPNUUISJe4",
                "title": "¿Qué es Mercurio Retrógrado? Explicación científica",
                "url": "https://www.youtube.com/watch?v=8CPNUUISJe4",
                "summary": "Explicación científica clara sobre por qué Mercurio parece retroceder y por qué no existe una relación causal con fallos tecnológicos.",
            }
        ],
        "sources": ["SWISS", "IAU-NASA", "KEP-1609", "HAN-1976", "BRA-1992", "GEO-2019"],
    },
    {
        "slug": "dignidades",
        "term": "Dignidades Esenciales (Domicilio, Exaltación, Detrimento, Caída)",
        "category": "Tradición clásica",
        "definition": (
            "Sistema clásico (Ptolomeo, Al-Biruni, Lilly) que describe la afinidad entre los siete planetas "
            "visibles y el signo donde se encuentran: Domicilio y Exaltación (afinidad directa) frente a "
            "Detrimento y Caída (aprendizaje creativo en territorio contrastante)."
        ),
        "deep_explanation": (
            "En la astrología tradicional (Claudio Ptolomeo, Doroteo de Sidón, Abu Rayhan al-Biruni y William "
            "Lilly), cada uno de los siete planetas visibles a simple vista «rige» uno o dos signos que comparten "
            "su temperamento simbólico (su Domicilio, como el Sol en Leo o la Luna en Cáncer) y tiene además "
            "un signo de Exaltación donde su función se eleva como un «invitado de honor» (como el Sol en Aries "
            "o Venus en Piscis).\n\n"
            "Cuando un planeta está en el signo opuesto a su domicilio se dice que está en Detrimento, y en el "
            "signo opuesto a su exaltación, en Caída. Como explican hoy historiadoras como Demetra George "
            "(2019), estas etiquetas nunca deberían leerse como «planeta bueno» versus «planeta malo»: la "
            "metáfora clásica correcta es la del anfitrión y el viajero. Un planeta en Domicilio tiene las "
            "llaves de casa y actúa de manera directa y convencional; uno en Detrimento o Caída está en un "
            "país extranjero donde las reglas habituales no bastan, lo que suele fomentar ingenio, perspectiva "
            "original y una conciencia más fina.\n\n"
            "Los planetas modernos descubiertos con telescopio (Urano, Neptuno y Plutón) y los nodos lunares "
            "no pertenecen a la tabla ptolemaica clásica; por eso AstroLab Open los etiqueta con transparencia "
            "como «Transpersonal / Punto»."
        ),
        "concrete_example": (
            "Marte en Aries está en Domicilio (actúa rápido y sin rodeos). Marte en Libra está en Detrimento "
            "clásico: lejos de ser «débil», suele expresarse como un estratega diplomático excelente para "
            "negociar acuerdos justos o defender causas con tacto."
        ),
        "sources": ["PTO-150", "DOR-075", "BIR-1029", "LIL-1647", "GEO-2019"],
    },
    {
        "slug": "peregrino",
        "term": "Planeta Peregrino",
        "category": "Tradición clásica",
        "definition": (
            "En la tradición clásica, un planeta es «peregrino» cuando no ocupa ninguno de sus signos de "
            "dignidad (Domicilio o Exaltación) ni de debilidad esencial (Detrimento o Caída). No es algo "
            "negativo: significa que se adapta libremente al signo, la casa y los aspectos que lo rodean."
        ),
        "deep_explanation": (
            "La palabra peregrino viene del latín peregrinus («viajero» o «forastero de paso»). En los "
            "manuales clásicos de William Lilly (1647), Al-Biruni (1029) y la síntesis contemporánea de "
            "Demetra George (2019), un planeta peregrino es aquel que viaja fuera de sus signos propios "
            "pero tampoco está en terreno opuesto: simplemente se hospeda en el signo de otro regente.\n\n"
            "Cuando ves «Peregrino» en tu tabla de planetas natales, no significa que ese planeta sea débil "
            "ni esté «perdido». En realidad ocurre en la mayoría de las posiciones planetarias de cualquier "
            "carta natal (si cada planeta tiene 1 o 2 domicilios, 1 exaltación, 1 o 2 detrimentos y 1 caída, "
            "casi la mitad de los 12 signos restantes son peregrinos). Su lectura práctica consiste en mirar "
            "quién es el «anfitrión» —el planeta regente del signo donde se encuentra—, en qué casa actúa y "
            "qué aspectos forma.\n\n"
            "Muchos astrólogos modernos aprecian los planetas peregrinos precisamente por su versatilidad: "
            "como un viajero curioso que aprende costumbres locales, pueden expresarse de forma muy creativa "
            "al combinar su función con el estilo del signo anfitrión."
        ),
        "concrete_example": (
            "Si tienes a Venus en Géminis, Venus es peregrina (no está en Tauro/Libra/Piscis ni en "
            "Aries/Escorpio/Virgo). Para entenderla bien, observas que se hospeda en la casa de Mercurio: "
            "suele mostrar afecto mediante la conversación ingeniosa, los mensajes cariñosos y la curiosidad "
            "compartida."
        ),
        "sources": ["LIL-1647", "BIR-1029", "GEO-2019", "PTO-150"],
    },
    {
        "slug": "secta",
        "term": "Secta (Carta Diurna o Nocturna)",
        "category": "Tradición clásica",
        "definition": (
            "Doctrina central de la astrología helenística basada en un hecho astronómico simple: si naciste "
            "de día (Sol sobre el horizonte) o de noche (Sol bajo el horizonte). Matiza qué planetas actúan "
            "con mayor comodidad simbólica en tu carta."
        ),
        "deep_explanation": (
            "Hecho astronómico (Swiss Ephemeris): la línea del horizonte (eje Ascendente–Descendente) divide "
            "tu carta en dos mitades exactas. Si el Sol está en las Casas VII a XII (por encima del horizonte), "
            "naciste de día y tu carta es de secta diurna; si está en las Casas I a VI (bajo el horizonte), "
            "naciste de noche y tu carta es de secta nocturna.\n\n"
            "En la tradición helenística (Doroteo de Sidón, Vettius Valens, Chris Brennan, Demetra George), "
            "los planetas clásicos se dividen en dos equipos o «sectas»: el equipo diurno (Sol, Júpiter y "
            "Saturno) y el equipo nocturno (Luna, Venus y Marte), mientras Mercurio se adapta según salga "
            "antes o después del Sol. La metáfora antigua era térmica y equilibradora: durante el día, la "
            "sobriedad fría de Saturno se templa con el calor solar y actúa de forma más constructiva; durante "
            "la noche, el ardor impulsivo de Marte se refresca y se canaliza con mayor templanza.\n\n"
            "Leída hoy sin fatalismo, la secta es un matiz fino muy útil: ayuda a comprender por qué en "
            "algunas cartas Júpiter o Saturno parecen más claros (diurnas) mientras en otras Venus o Marte "
            "resuenan con mayor fluidez (nocturnas)."
        ),
        "concrete_example": (
            "Si naciste a las 15:00 (carta diurna), el Sol es tu luminaria principal de secta y Saturno tiende "
            "a expresarse como estructura constructiva y disciplina paciente; si naciste a las 02:00 (carta "
            "nocturna), la Luna cobra protagonismo y Venus o Marte se sienten particularmente a gusto."
        ),
        "sources": ["DOR-075", "VAL-175", "BREN-2017", "GEO-2019", "SWISS"],
    },
    {
        "slug": "transitos",
        "term": "Tránsito Planetario",
        "category": "Tiempo y Ciclos",
        "definition": (
            "Relación angular entre la posición real de un planeta hoy en el cielo y un punto de tu carta "
            "natal. Los planetas rápidos (Luna, Mercurio, Venus) marcan climas breves de horas o días; los "
            "lentos (Saturno, Urano, Neptuno, Plutón) acompañan procesos largos de meses o años."
        ),
        "deep_explanation": (
            "Astronómicamente, tu carta natal es una fotografía congelada del cielo al nacer, mientras los "
            "planetas reales siguen orbitando cada día. Cuando el cielo de hoy forma un aspecto estrecho "
            "(conjunción, sextil, cuadratura, trígono u oposición) con uno de tus planetas natales, hablamos "
            "de un tránsito.\n\n"
            "Como explican Robert Hand (Planets in Transit, 1976) y Bernadette Brady (1992), un error común "
            "al empezar es darle el mismo peso a todos los tránsitos. La Luna forma aspectos todos los días "
            "y dura apenas unas horas (como una brisa pasajera); Mercurio, Venus y Marte marcan semanas "
            "concretas de conversación, disfrute o actividad; en cambio, Júpiter, Saturno, Urano, Neptuno y "
            "Plutón avanzan tan despacio —y a menudo hacen tres pasadas por retrogradación— que simbolizan "
            "capítulos biográficos de maduración que se desarrollan a lo largo de meses o un par de años.\n\n"
            "En lectura humanista, un tránsito no «causa» eventos externos ni te quita agencia: funciona como "
            "un pronóstico simbólico del clima para elegir mejores preguntas, cuidados y tiempos de acción."
        ),
        "concrete_example": (
            "Un tránsito de la Luna sobre tu Venus natal dura unas 4 horas y puede coincidir con una tarde "
            "agradable para escuchar música o cenar con amigos. En cambio, Saturno en tránsito sobre tu Sol "
            "dura varios meses e invita a reorganizar prioridades laborales o hábitos con mayor realismo."
        ),
        "sources": ["SWISS", "HAN-1976", "BRA-1992", "GRE-1976"],
    },
    {
        "slug": "retornos",
        "term": "Retornos Planetarios (Solar, de Saturno, de Júpiter y Nodales)",
        "category": "Tiempo y Ciclos",
        "definition": (
            "Un retorno ocurre cuando un planeta en el cielo completa una vuelta entera de 360° y regresa "
            "exactamente al grado que ocupaba al nacer. Los grandes retornos marcan umbrales naturales de "
            "renovación y balance a lo largo de la vida."
        ),
        "deep_explanation": (
            "Hecho astronómico (Swiss Ephemeris / IAU-NASA): cada cuerpo del Sistema Solar tiene un periodo "
            "orbital preciso. El Sol regresa a su grado natal cada año (Retorno Solar o «Revolución Solar», "
            "cerca de tu cumpleaños), Júpiter cada ~11,86 años, los Nodos Lunares cada ~18,6 años y Saturno "
            "cada ~29,46 años.\n\n"
            "La tradición de ciclos y psicología moderna (Dane Rudhyar, Liz Greene, Robert Hand y Bernadette "
            "Brady) lee estos retornos como el reloj natural del desarrollo humano: a los ~12, 24, 36 y 48 "
            "años el Retorno de Júpiter simboliza ventanas de expansión y nuevos horizontes; hacia los ~18–19, "
            "37 y 56 años el Retorno Nodal señala giros de rumbo y etapas cumplidas; y alrededor de los ~29 y "
            "~59 años el célebre Retorno de Saturno invita a consolidar madurez, oficio y límites propios.\n\n"
            "Ningún retorno es una «prueba cruel» ni trae catástrofes automáticas: son invitaciones serenas "
            "a hacer balance de lo construido y actualizar tus compromisos a la persona que eres hoy."
        ),
        "concrete_example": (
            "Cerca de los 29 años (primer Retorno de Saturno), muchas personas sienten naturalmente ganas de "
            "dejar de vivir según expectativas heredadas y tomar decisiones adultas claras sobre su oficio, "
            "su vivienda o sus relaciones más importantes."
        ),
        "sources": ["SWISS", "IAU-NASA", "RUD-1936", "GRE-1976", "HAN-1976", "BRA-1992"],
    },
    {
        "slug": "nodos-lunares",
        "term": "Fases Lunares y Nodos Lunares",
        "category": "Astronomía",
        "definition": (
            "Las fases lunares reflejan el ángulo cambiante entre el Sol y la Luna (~29,5 días). Los Nodos "
            "Lunares (Norte y Sur) son los dos puntos matemáticos donde la órbita lunar cruza la eclíptica: "
            "el eje que hace posibles los eclipses."
        ),
        "deep_explanation": (
            "Hecho astronómico (IAU/NASA): la Luna tarda ~27,3 días en dar una vuelta respecto a las estrellas "
            "(mes sidéreo), pero como la Tierra también avanza alrededor del Sol, necesita ~29,53 días para "
            "volver a alinearse con el Sol y repetir la misma fase (mes sinódico: Luna Nueva a 0°, Cuarto "
            "Creciente a 90°, Luna Llena a 180° y Cuarto Menguante a 270°). Además, la órbita de la Luna está "
            "inclinada ~5,14° respecto a la eclíptica; por eso no hay eclipses cada mes, sino únicamente cuando "
            "una Luna Nueva o Llena ocurre cerca de uno de los dos puntos de cruce llamados Nodos Lunares.\n\n"
            "El Nodo Norte (ascendente, ☊) y el Nodo Sur (descendente, ☋) siempre están exactamente a 180° "
            "entre sí y retroceden lentamente dando una vuelta completa al zodíaco cada ~18,6 años. En la "
            "astrología védica clásica (BPHS) reciben los nombres de Rahu y Ketu; en la astrología psicológica "
            "y humanista (Rudhyar, Brady), el eje nodal se lee como el equilibrio entre hábitos conocidos que "
            "ya dominas (Nodo Sur) y aprendizajes nuevos que amplían tu horizonte (Nodo Norte).\n\n"
            "Separar ciencia y símbolo aquí es especialmente enriquecedor: los eclipses y las fases son pura "
            "geometría orbital predecible con siglos de antelación, mientras que su uso en un diario personal "
            "sirve como ritmo poético de comienzos (Luna Nueva) y balances (Luna Llena)."
        ),
        "concrete_example": (
            "Si tienes Nodo Sur en Capricornio y Nodo Norte en Cáncer, simbólicamente ya sabes ser responsable "
            "y sostener metas prácticas (Capricornio), y la vida te invita a equilibrarlo cultivando ternura, "
            "hogar y descanso emocional (Cáncer)."
        ),
        "video": {
            "youtube_id": "0pv0qwBNgm4",
            "title": "Ciclo lunar, periodo sidéreo/sinódico y Nodos Lunares",
            "url": "https://www.youtube.com/watch?v=0pv0qwBNgm4",
            "summary": "Explica las fases de la Luna y por qué los eclipses ocurren únicamente cuando la Luna cruza los nodos de la eclíptica.",
        },
        "sources": ["SWISS", "IAU-NASA", "BPHS", "RUD-1936", "BRA-1992"],
    },
    {
        "slug": "transpersonales",
        "term": "Planetas Transpersonales: Urano, Neptuno y Plutón",
        "category": "Interpretación",
        "definition": (
            "Descubiertos con telescopio entre 1781 y 1930, no pertenecen a la astrología clásica de los "
            "siete planetas visibles. Por sus órbitas largas marcan generaciones enteras y, en lectura "
            "psicológica, cobran tono personal a través de su casa y aspectos."
        ),
        "deep_explanation": (
            "Hecho astronómico (IAU/NASA): hasta 1781 la humanidad solo conocía los siete astros visibles a "
            "simple vista (Sol, Luna, Mercurio, Venus, Marte, Júpiter y Saturno). El descubrimiento telescópico "
            "de Urano (1781, órbita de ~84 años), Neptuno (1846, ~165 años) y el planeta enano Plutón (1930, "
            "~248 años) amplió el mapa del Sistema Solar.\n\n"
            "En la astrología psicológica junguiana (Dane Rudhyar, Liz Greene, Robert Hand), estos tres "
            "cuerpos se denominan «transpersonales» o «generacionales» porque permanecen entre 7 y 30 años "
            "en un mismo signo: todos tus compañeros de escuela comparten el mismo signo de Neptuno y Plutón. "
            "Por eso, para leerlos en clave personal no te fijes tanto en su signo como en la casa natal donde "
            "caen y en si forman aspectos estrechos con tu Sol, Luna, Ascendente, Mercurio, Venus o Marte.\n\n"
            "Simbólicamente representan tres impulsos profundos de cambio que trascienden la rutina: Urano "
            "(innovación y libertad), Neptuno (imaginación, arte y compasión) y Plutón (transformación honda "
            "y resiliencia). Como subraya Liz Greene, lejos de temerles, se integran mejor con conciencia y "
            "pies en la tierra."
        ),
        "concrete_example": (
            "Dos amigos nacidos el mismo año tienen ambos a Urano en Capricornio. Sin embargo, si uno lo "
            "tiene en Casa X puede innovar en su carrera profesional, mientras que si el otro lo tiene en "
            "Casa IV puede valorar formas originales y libres de construir su hogar."
        ),
        "sources": ["SWISS", "IAU-NASA", "GRE-1976", "RUD-1936", "HAN-1976"],
    },
    {
        "slug": "nakshatra",
        "term": "Nakshatra (Astrología Védica / Jyotish)",
        "category": "Escuelas",
        "definition": (
            "Cada una de las 27 mansiones lunares de 13°20' en las que el Jyotish divide el zodíaco sidéreo. "
            "La Nakshatra donde se encontraba la Luna al nacer es uno de los indicadores simbólicos más "
            "apreciados en la tradición india."
        ),
        "deep_explanation": (
            "Mientras la astrología occidental divide la eclíptica en 12 signos solares de 30°, la tradición "
            "védica clásica (Brihat Parashara Hora Shastra) añade una subdivisión mucho más fina ligada al "
            "recorrido diario de la Luna: 27 sectores exactos de 13°20' cada uno (27 × 13°20' = 360°), "
            "aproximadamente el arco que la Luna recorre cada día a lo largo de su mes sidéreo de ~27,3 días.\n\n"
            "Cada Nakshatra tiene su nombre sánscrito (como Ashwini, Rohini, Pushya o Revati), un símbolo "
            "poético tradicional y una cualidad anímica particular. En el Jyotish, la Nakshatra de la Luna "
            "natal (Janma Nakshatra) se considera incluso más íntima y matizada que el signo solar, porque "
            "retrata el pulso de la mente, la memoria emocional y el ritmo cotidiano de la persona.\n\n"
            "En AstroLab Open calculamos tu Nakshatra con precisión astronómica real mediante el Ayanamsa "
            "Lahiri/Chitrapaksha (adoptado oficialmente en la India en 1955) para ofrecerte una ventana "
            "respetuosa y educativa a esta tradición milenaria."
        ),
        "concrete_example": (
            "Dos personas con la Luna sidérea en Tauro pueden pertenecer a Nakshatras distintas: una a "
            "Rohini (símbolo del carro y la fertilidad creativa) y otra a Mrigashira (símbolo de la búsqueda "
            "curiosa), aportando matices emocionales muy diferentes dentro del mismo signo."
        ),
        "sources": ["BPHS", "SWISS", "IAU-NASA"],
    },
    {
        "slug": "bazi",
        "term": "BaZi (Cuatro Pilares del Destino) y Wu Xing",
        "category": "Escuelas",
        "definition": (
            "Sistema clásico chino basado en el calendario solar sexagenario (Año, Mes, Día y Hora de "
            "nacimiento). Analiza el equilibrio dinámico de los Cinco Movimientos (Madera, Fuego, Tierra, "
            "Metal y Agua) alrededor del Maestro del Día."
        ),
        "deep_explanation": (
            "En Occidente suele conocerse solo el «animal del año» del horóscopo chino, pero la tradición "
            "clásica consolidada por Xu Ziping en la dinastía Song (siglo X) es mucho más matizada: el BaZi "
            "(«Ocho Caracteres») construye cuatro pilares —Año, Mes, Día y Hora— combinando 10 Troncos "
            "Celestes y 12 Ramas Terrestres (ciclo sexagenario de 60 pares).\n\n"
            "Un detalle astronómico clave que mucha gente desconoce: el BaZi se rige por el calendario solar "
            "de los 24 términos solares (Jieqi), calculados a partir de la longitud eclíptica exacta del Sol, "
            "y NO por el Año Nuevo Lunar. Así, el año solar BaZi comienza siempre en Li Chun (cuando el Sol "
            "alcanza los 315° de longitud eclíptica, hacia el 4 de febrero).\n\n"
            "El corazón de la lectura es el «Maestro del Día» (el Tronco Celeste del día en que naciste) "
            "relacionado con el equilibrio de los Cinco Movimientos o Wu Xing: Madera (crecimiento), Fuego "
            "(expresión), Tierra (estabilidad), Metal (orden y discernimiento) y Agua (fluidez y reflexión). "
            "Leído en clave reflexiva, invita a preguntarse qué cualidad conviene cultivar para recuperar armonía."
        ),
        "concrete_example": (
            "Alguien nacido el 25 de enero pertenece todavía al año solar BaZi anterior porque el Sol aún no "
            "ha cruzado Li Chun (~4 de febrero). Además, su Maestro del Día puede ser «Agua Yin», matizando "
            "profundamente el carácter del animal de su año."
        ),
        "sources": ["BAZI-ZIPING", "SWISS", "IAU-NASA"],
    },
    {
        "slug": "sinastria",
        "term": "Sinastría (Comparación de Cartas)",
        "category": "Interpretación",
        "definition": (
            "Técnica que compara dos cartas natales para observar cómo interactúan sus elementos y qué "
            "aspectos forman los planetas de una persona con los de la otra. Sirve para comprender estilos "
            "distintos de comunicación y cuidado, nunca para dictar si un vínculo «sirve o no»."
        ),
        "deep_explanation": (
            "En la sinastría se superponen dos mapas natales —de pareja, amistad, familia o equipo de trabajo— "
            "para detectar tanto puntos de entendimiento espontáneo (como trígonos, sextiles o afinidad "
            "elemental) como diferencias de ritmo o temperamento (cuadraturas, oposiciones o elementos "
            "contrastantes), siguiendo el marco de Stephen Arroyo (1975) y Dane Rudhyar (1936).\n\n"
            "Es fundamental despejar un mito muy extendido: no existen signos «incompatibles» ni cartas "
            "condenadas al fracaso. De hecho, las relaciones duraderas suelen combinar afinidades que dan "
            "refugio con contrastes que estimulan el crecimiento mutuo; lo que genera desgaste no es la "
            "diferencia de signos, sino asumir que la otra persona debería sentir o decidir exactamente "
            "igual que uno.\n\n"
            "Desde la perspectiva del pensamiento crítico (Forer 1949; Carlson 1985), la sinastría nunca "
            "sustituye el diálogo honesto, el respeto ni los acuerdos reales: su mayor utilidad es abrir "
            "conversaciones amables sobre cómo se cuida y se comunica cada persona."
        ),
        "concrete_example": (
            "Una persona con fuerte Tierra (práctica y pausada) junto a otra con fuerte Fuego (espontánea e "
            "impulsiva) no son «opuestos imposibles»: si se entienden, una aporta el impulso para empezar "
            "proyectos y la otra la constancia para llevarlos a buen puerto."
        ),
        "sources": ["ARR-1975", "PTO-150", "RUD-1936", "EPIST-FORER"],
    },
    {
        "slug": "tarot-reflexivo",
        "term": "Tarot Reflexivo y Arcanos Mayores",
        "category": "Simbolismo",
        "definition": (
            "Los 22 Arcanos Mayores de la baraja Rider-Waite-Smith (A. E. Waite y Pamela Colman Smith, 1910) "
            "condensan escenas arquetípicas sobre decisiones, cambio y aprendizaje. En AstroLab Open se "
            "emplean como espejo simbólico para reflexionar sobre el presente, nunca como adivinación."
        ),
        "deep_explanation": (
            "El Tarot nació en la Italia renacentista del siglo XV como un juego de cartas ilustrado y con "
            "los siglos se convirtió en un rico repertorio de imágenes simbólicas. En 1909–1910, Arthur "
            "Edward Waite y la artista Pamela Colman Smith crearon la baraja Rider-Waite-Smith, cuyas "
            "escenas llenas de detalles cotidianos se volvieron el estándar iconográfico moderno.\n\n"
            "En la segunda mitad del siglo XX, autoras y pensadores como Rachel Pollack (Seventy-Eight "
            "Degrees of Wisdom, 1980) y Alejandro Jodorowsky & Marianne Costa (La vía del Tarot, 2004) "
            "consolidaron la lectura psicológica y proyectiva: los 22 Arcanos Mayores (del 0, El Loco, al "
            "XXI, El Mundo) no predicen un futuro rígido, sino que funcionan como metáforas visuales que "
            "ayudan a explorar emociones, dilemas y perspectivas nuevas.\n\n"
            "Por eso en AstroLab Open cada carta viene acompañada de su luz y su sombra, su iconografía "
            "clásica y una pregunta abierta para tu diario personal —incluso cartas temidas en el cine como "
            "La Muerte o La Torre se leen aquí con serenidad como cierres de ciclo y honestidad liberadora."
        ),
        "concrete_example": (
            "Si en una semana de dudas laborales sacas El Ermitaño, no significa que «te quedarás solo»: "
            "te invita a preguntarte qué respuesta honesta aparecería si te dieras una tarde sin ruido ni "
            "opiniones externas para pensar con calma."
        ),
        "sources": ["WAI-1910", "POL-1980", "JOD-2004", "RUD-1936"],
    },
    {
        "slug": "forer",
        "term": "Efecto Barnum / Forer y Lectura Crítica",
        "category": "Pensamiento Crítico",
        "definition": (
            "Sesgo cognitivo demostrado por Bertram Forer (1949) por el cual tendemos a sentir como muy "
            "precisas descripciones amplias y halagadoras que aplican a casi cualquiera. AstroLab Open "
            "lo visibiliza para fomentar un uso honesto, lúcido y libre."
        ),
        "deep_explanation": (
            "En 1949, el psicólogo Bertram R. Forer entregó a sus estudiantes un «perfil personalizado» y les "
            "pidió calificar su precisión del 0 al 5; el promedio fue 4,26. Luego reveló que todos habían "
            "recibido exactamente el mismo texto compuesto por frases universales («tienes una gran necesidad "
            "de que los demás te aprecien», «a veces dudas de tus decisiones»). Décadas después, Shawn "
            "Carlson publicó en Nature (1985) un experimento doble ciego que mostró que los astrólogos no "
            "superaban el azar al emparejar cartas natales con perfiles psicológicos estandarizados.\n\n"
            "Reconocer esta evidencia científica no impide disfrutar la astrología ni el Tarot como lenguajes "
            "simbólicos, culturales e introspectivos —del mismo modo que sabemos que una novela es ficción y "
            "aun así nos ayuda a comprendernos mejor—. Ya en 1610, Johannes Kepler defendía en Tertius "
            "Interveniens una postura lúcida que rechazaba tanto la credulidad fatalista como el desprecio "
            "sin examen.\n\n"
            "Por eso en AstroLab Open cada afirmación cita sus fuentes, se separa siempre el hecho astronómico "
            "de la metáfora tradicional y el Diario de Verificación incluye un grupo de control aleatorio para "
            "que puedas observar con honestidad qué te aporta reflexión real."
        ),
        "concrete_example": (
            "Cuando leas una descripción de tu carta, pregúntate: «¿Esto describe algo concreto de mí que no "
            "aplicaría a casi cualquier ser humano, o me resulta útil simplemente porque me hizo pensar en "
            "un tema importante hoy?». Ambas respuestas son valiosas cuando se miran con lucidez."
        ),
        "sources": ["EPIST-FORER", "KEP-1609", "SWISS"],
    },
]

_HEMISPHERE_NOTES: dict[str, str] = {
    "Aries": "Equinoccio de marzo: abre la primavera en el hemisferio norte y el otoño en el hemisferio sur.",
    "Tauro": "Tramo central de la estación iniciada en marzo (primavera en el norte, otoño en el sur).",
    "Géminis": "Cierre de la estación antes del solsticio de junio (fin de primavera boreal / otoño austral).",
    "Cáncer": "Solsticio de junio: día más largo en el hemisferio norte (inicio de verano) y noche más larga en el sur (inicio de invierno).",
    "Leo": "Corazón de la estación iniciada en junio (pleno verano en el norte, pleno invierno en el sur).",
    "Virgo": "Semanas previas al equinoccio de septiembre (transición hacia el otoño boreal y la primavera austral).",
    "Libra": "Equinoccio de septiembre: equilibrio de luz día/noche; abre el otoño en el norte y la primavera en el sur.",
    "Escorpio": "Tramo central de la estación iniciada en septiembre (otoño en el norte, primavera en el sur).",
    "Sagitario": "Semanas previas al solsticio de diciembre (cierre del otoño boreal y de la primavera austral).",
    "Capricornio": "Solsticio de diciembre: inicio del invierno en el hemisferio norte y del verano en el sur.",
    "Acuario": "Corazón de la estación iniciada en diciembre (pleno invierno en el norte, pleno verano en el sur).",
    "Piscis": "Cierre del ciclo solar anual antes del equinoccio de marzo (fin del invierno boreal / verano austral).",
}


def get_sign_by_index(index: int) -> dict:
    return SIGNS[index % 12]


def get_essential_dignity(planet_name: str, sign_name: str) -> dict:
    table = ESSENTIAL_DIGNITIES.get(planet_name)
    if not table:
        return {
            "status": "Transpersonal / Punto",
            "explanation": "Los planetas descubiertos con telescopio (Urano, Neptuno, Plutón) y el Nodo Norte no forman parte de la tabla clásica de dignidades de Ptolomeo.",
            "sources": resolve_sources(["PTO-150", "GRE-1976"]),
        }
    for key, label in [
        ("domicilio", "Domicilio"),
        ("exaltacion", "Exaltación"),
        ("detrimento", "Detrimento"),
        ("caida", "Caída"),
    ]:
        if sign_name in table[key]:
            return {
                "status": label,
                "explanation": DIGNITY_EXPLANATIONS[label],
                "sources": resolve_sources(["PTO-150", "BIR-1029", "LIL-1647", "GEO-2019"]),
            }
    return {
        "status": "Peregrino",
        "explanation": DIGNITY_EXPLANATIONS["Peregrino"],
        "sources": resolve_sources(["LIL-1647", "BIR-1029", "GEO-2019"]),
    }


def get_glossary(query: str = "") -> list[dict]:
    items = []
    q = query.strip().lower()
    for entry in GLOSSARY:
        if q:
            haystack = " ".join(
                [
                    entry["term"],
                    entry["slug"],
                    entry["category"],
                    entry["definition"],
                    entry.get("deep_explanation", ""),
                    entry.get("concrete_example", ""),
                ]
            ).lower()
            if q not in haystack:
                continue
        items.append(
            {
                **entry,
                "source_details": resolve_sources(entry["sources"]),
            }
        )
    return items


def get_glossary_by_slug(slug: str) -> dict | None:
    """Return a single glossary entry enriched with resolved sources by its slug."""
    target = slug.strip().lower()
    for entry in GLOSSARY:
        if entry["slug"].lower() == target:
            return {
                **entry,
                "source_details": resolve_sources(entry["sources"]),
            }
    return None


def get_atlas_catalog() -> dict:
    """Devuelve el catálogo enciclopédico permanente (12 signos, 11 planetas, 12 casas, 5 aspectos, ciclos de vida y guía en 3 pasos)."""
    from src.core.editorial_content import BEGINNER_GUIDE_STEPS, SIGN_SEASON_ESSAYS, list_life_cycle_guides

    signs_enriched: list[dict] = []
    for sign in SIGNS:
        essay = SIGN_SEASON_ESSAYS.get(sign["name"], {})
        merged_source_ids = list(dict.fromkeys([*sign["sources"], *essay.get("sources", [])]))
        signs_enriched.append(
            {
                **sign,
                "hemisphere_note": _HEMISPHERE_NOTES.get(sign["name"], sign["season_note"]),
                "season_title": essay.get("season_title", f"Temporada de {sign['name']}"),
                "editorial_note": essay.get("editorial_note", sign["summary"]),
                "classical_vs_modern": essay.get("classical_vs_modern", ""),
                "sources": merged_source_ids,
                "source_details": resolve_sources(merged_source_ids),
            }
        )

    planets_enriched: list[dict] = [
        {
            "name": name,
            **meta,
            "source_details": resolve_sources(meta["sources"]),
        }
        for name, meta in PLANETS_META.items()
    ]

    houses_enriched: list[dict] = [
        {
            **house,
            "source_details": resolve_sources(house["sources"]),
        }
        for house in HOUSES_META
    ]

    aspects_enriched: list[dict] = [
        {
            "name": name,
            **meta,
            "source_details": resolve_sources(meta["sources"]),
        }
        for name, meta in ASPECTS_META.items()
    ]

    return {
        "signs": signs_enriched,
        "planets": planets_enriched,
        "houses": houses_enriched,
        "aspects": aspects_enriched,
        "beginner_guide": BEGINNER_GUIDE_STEPS,
        "life_cycles": list_life_cycle_guides(),
    }


