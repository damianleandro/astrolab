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
        "reflection": "¿Dónde te conviene dar el primer paso hoy sin esperar condiciones perfectas, y dónde te ayudaría contar hasta diez antes de reaccionar?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿Qué parte de tu rutina te nutre de verdad y qué costumbre mantienes solo por inercia?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿Qué tema despierta hoy tu curiosidad genuina y cuál de tus múltiples intereses merece foco sostenido?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿Qué te hace sentir verdaderamente en casa, y cómo puedes cuidar sin descuidarte?",
        "sources": ["PTO-150", "LIL-1647", "ARR-1975"],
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
        "reflection": "¿Qué proyecto o gesto creativo quieres hacer por pura alegría, más allá del aplauso externo?",
        "sources": ["PTO-150", "LIL-1647", "RUD-1936"],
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
        "reflection": "¿Dónde tu ojo crítico está ayudando a mejorar algo real, y dónde te conviene soltar el perfeccionismo?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿En qué decisión reciente buscaste agradar a todos en lugar de equilibrar también tu propia necesidad?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿Qué verdad incómoda, si la miras de frente hoy, te devolvería paz y energía?",
        "sources": ["PTO-150", "GRE-1976", "ARR-1975"],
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
        "reflection": "¿Qué convicción o horizonte te entusiasma ahora, y qué detalle práctico necesita para aterrizar?",
        "sources": ["PTO-150", "ARR-1975", "RUD-1936"],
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
        "reflection": "¿Qué meta de largo plazo merece tu disciplina hoy, y qué carga ajena puedes dejar de cargar?",
        "sources": ["PTO-150", "GRE-1976", "ARR-1975"],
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
        "reflection": "¿Dónde tu mirada independiente aporta una solución fresca, y dónde te conviene acercarte más al plano afectivo?",
        "sources": ["PTO-150", "GRE-1976", "RUD-1936"],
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
        "reflection": "¿Qué inspiración o intuición merece un espacio concreto en tu semana, y qué límite sano protege tu calma?",
        "sources": ["PTO-150", "GRE-1976", "ARR-1975"],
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
        "retrograde_note": "El Sol nunca retrograda desde nuestra perspectiva geocéntrica.",
        "sources": ["SWISS", "PTO-150", "RUD-1936"],
    },
    "Luna": {
        "id": "luna",
        "glyph": "☽",
        "category": "Luminaria",
        "question": "¿Qué necesito para sentirme seguro, cuidado y en calma?",
        "astronomy": "Satélite natural de la Tierra; recorre todo el zodíaco en ~27,3 días (mes sidéreo) y cambia de signo cada ~2,5 días.",
        "plain_meaning": "Simboliza el mundo emocional, los hábitos cotidianos, la memoria afectiva, la intuición y las reacciones instintivas.",
        "retrograde_note": "La Luna nunca retrograda desde nuestra perspectiva geocéntrica.",
        "sources": ["SWISS", "PTO-150", "ARR-1975"],
    },
    "Mercurio": {
        "id": "mercurio",
        "glyph": "☿",
        "category": "Planeta personal",
        "question": "¿Cómo pienso, aprendo, converso y tomo decisiones diarias?",
        "astronomy": "Planeta más cercano al Sol; nunca se aleja más de ~28° del Sol visto desde la Tierra.",
        "plain_meaning": "Gobierna el lenguaje, la curiosidad, el razonamiento, la escritura, el intercambio y la coordinación práctica.",
        "retrograde_note": (
            "Mercurio retrógrado es un efecto óptico normal (ocurre 3 veces al año cuando la Tierra y Mercurio "
            "se adelantan en sus órbitas). Tradicionalmente no es 'mala suerte': invita a revisar, releer, "
            "confirmar acuerdos y repensar en lugar de apurarse."
        ),
        "sources": ["SWISS", "PTO-150", "HAN-1976"],
    },
    "Venus": {
        "id": "venus",
        "glyph": "♀",
        "category": "Planeta personal",
        "question": "¿Qué valoro, cómo doy y recibo afecto y qué me parece bello?",
        "astronomy": "Segundo planeta desde el Sol; nunca se separa más de ~48° del Sol visto desde la Tierra.",
        "plain_meaning": "Expresa el estilo afectivo, el gusto estético, el placer, el deseo de armonía y la relación con los valores y recursos.",
        "retrograde_note": (
            "Cuando Venus retrograda (cada ~18 meses durante ~40 días), la tradición sugiere revisar deseos, "
            "vínculos y criterios de valor hacia adentro antes de grandes cambios estéticos o afectivos."
        ),
        "sources": ["SWISS", "PTO-150", "ARR-1975"],
    },
    "Marte": {
        "id": "marte",
        "glyph": "♂",
        "category": "Planeta personal",
        "question": "¿Cómo actúo, pongo límites, defiendo lo mío y canalizo la energía?",
        "astronomy": "Primer planeta exterior a la órbita terrestre; completa una vuelta zodiacal en casi 2 años.",
        "plain_meaning": "Simboliza la iniciativa, el coraje, el deseo activo, la afirmación personal y cómo manejamos el conflicto o el esfuerzo.",
        "retrograde_note": (
            "Marte retrógrado (cada ~2 años) sugiere redirigir la acción hacia estrategias internas, "
            "revisar dónde gastamos energía y evitar luchas impulsivas."
        ),
        "sources": ["SWISS", "PTO-150", "LIL-1647"],
    },
    "Júpiter": {
        "id": "jupiter",
        "glyph": "♃",
        "category": "Planeta social",
        "question": "¿Dónde crezco, confío, enseño y encuentro sentido amplio?",
        "astronomy": "Mayor planeta del Sistema Solar; tarda ~11,86 años en recorrer los 12 signos (~1 año por signo).",
        "plain_meaning": "Asociado con la expansión, la generosidad, el aprendizaje superior, la ética y las oportunidades de crecimiento.",
        "retrograde_note": (
            "Júpiter retrograda ~4 meses al año; en astrología reflexiva enfatiza el crecimiento interior, "
            "la filosofía personal y la revisión de expectativas demasiado amplias."
        ),
        "sources": ["SWISS", "PTO-150", "HAN-1976"],
    },
    "Saturno": {
        "id": "saturno",
        "glyph": "♄",
        "category": "Planeta social",
        "question": "¿Dónde construyo madurez, disciplina, límites y maestría real?",
        "astronomy": "Último planeta visible a simple vista en la antigüedad; tarda ~29,5 años en dar la vuelta al zodíaco (~2,5 años por signo).",
        "plain_meaning": "Representa la estructura, el tiempo, la responsabilidad, los límites saludables y los logros que requieren esfuerzo paciente.",
        "retrograde_note": (
            "Saturno retrograda ~4,5 meses al año; invita a revisar compromisos, estructuras internas y "
            "la diferencia entre responsabilidad genuina y autoexigencia rígida."
        ),
        "sources": ["SWISS", "PTO-150", "GRE-1976"],
    },
    "Urano": {
        "id": "urano",
        "glyph": "♅",
        "category": "Planeta transpersonal",
        "question": "¿Dónde busco libertad, innovación y romper rutinas obsoletas?",
        "astronomy": "Descubierto telescópicamente en 1781; tarda ~84 años en completar su órbita (~7 años por signo).",
        "plain_meaning": "Planeta generacional y de individuación: señala originalidad, cambios súbitos, independencia y pensamiento libre.",
        "retrograde_note": (
            "Urano retrograda ~5 meses al año; en cartas natales es muy común (~40% de las personas) "
            "y acentúa una necesidad más silenciosa o interna de autenticidad."
        ),
        "sources": ["SWISS", "RUD-1936", "GRE-1976"],
    },
    "Neptuno": {
        "id": "neptuno",
        "glyph": "♆",
        "category": "Planeta transpersonal",
        "question": "¿Dónde fluyen mi imaginación, mi empatía y mis ideales?",
        "astronomy": "Descubierto en 1846 mediante cálculo matemático; tarda ~165 años en recorrer el zodíaco (~14 años por signo).",
        "plain_meaning": "Simboliza los sueños, la inspiración artística, la compasión y la disolución de fronteras — también advierte sobre idealizaciones.",
        "retrograde_note": (
            "Neptuno retrograda ~5 meses al año; orienta la sensibilidad hacia el mundo interior, "
            "los sueños y la intuición privada."
        ),
        "sources": ["SWISS", "GRE-1976", "HAN-1976"],
    },
    "Plutón": {
        "id": "pluton",
        "glyph": "♇",
        "category": "Planeta transpersonal",
        "question": "¿Qué procesos profundos me transforman y renuevan?",
        "astronomy": "Planeta enano del cinturón de Kuiper descubierto en 1930; órbita elíptica de ~248 años (12 a 30 años por signo).",
        "plain_meaning": "En astrología psicológica moderna señala procesos de transformación profunda, poder personal, crisis que cierran ciclos y regeneración.",
        "retrograde_note": (
            "Plutón retrograda ~5–6 meses al año; en una carta natal suele indicar procesos de transformación "
            "intensos que se gestan primero en la intimidad."
        ),
        "sources": ["SWISS", "GRE-1976", "HAN-1976"],
    },
    "Nodo Norte": {
        "id": "nodo_norte",
        "glyph": "☊",
        "category": "Punto lunar",
        "question": "¿Hacia qué cualidades nuevas estoy invitado a crecer?",
        "astronomy": "No es un planeta físico, sino el punto matemático donde la órbita de la Luna cruza la eclíptica hacia el norte (relacionado con los eclipses).",
        "plain_meaning": "En astrología evolutiva y védica (Rahu), el Nodo Norte señala territorio de aprendizaje y expansión fuera de la zona de confort habitual.",
        "retrograde_note": "Los nodos lunares se desplazan casi siempre en sentido retrógrado (~18,6 años por ciclo completo).",
        "sources": ["SWISS", "BPHS", "RUD-1936"],
    },
}

HOUSES_META: list[dict] = [
    {
        "number": 1,
        "name": "Casa I · El Ascendente",
        "area": "Identidad visible, presencia, cuerpo y forma de iniciar",
        "plain_meaning": "Es la puerta de entrada de tu carta: cómo te muestras al mundo, tu primera impresión y la lente con la que abordas la vida.",
        "reflection": "¿Qué primera energía pones en marcha cuando llegas a un entorno nuevo?",
        "sources": ["VAL-175", "BREN-2017", "RUD-1936"],
    },
    {
        "number": 2,
        "name": "Casa II · Recursos y Valores",
        "area": "Economía personal, talentos prácticos y autoestima material",
        "plain_meaning": "Habla de cómo generas sustento, qué valoras de verdad y qué te brinda estabilidad concreta en el día a día.",
        "reflection": "¿Qué habilidades propias sostienen tu bienestar más allá del dinero?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 3,
        "name": "Casa III · Comunicación y Entorno Cercano",
        "area": "Aprendizaje cotidiano, escritura, hermanos, vecinos y viajes cortos",
        "plain_meaning": "Muestra cómo procesas información cercana, cómo conversas y cómo te vinculas con tu entorno diario.",
        "reflection": "¿Qué conversación o aprendizaje cotidiano merece más atención?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 4,
        "name": "Casa IV · Raíces y Hogar",
        "area": "Familia de origen, privacidad, hogar interior y memoria",
        "plain_meaning": "Representa la base emocional más íntima: tu historia familiar, tu sentido de pertenencia y el espacio donde descansas.",
        "reflection": "¿Qué herencia emocional quieres conservar y cuál prefieres transformar?",
        "sources": ["VAL-175", "RUD-1936"],
    },
    {
        "number": 5,
        "name": "Casa V · Creatividad y Disfrute",
        "area": "Expresión personal, juego, romances, arte e hijos",
        "plain_meaning": "Es el escenario de lo que haces por placer y autenticidad: hobbies, creación artística, afectos gozosos y vitalidad.",
        "reflection": "¿Qué actividad te hace perder la noción del tiempo por puro disfrute?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 6,
        "name": "Casa VI · Rutina, Oficio y Salud",
        "area": "Hábitos diarios, trabajo cotidiano, bienestar físico y servicio",
        "plain_meaning": "Describe tu relación con la organización, los cuidados del cuerpo, las tareas diarias y cómo haces funcionar la vida práctica.",
        "reflection": "¿Qué pequeño hábito diario tendría el mayor impacto positivo en tu energía?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 7,
        "name": "Casa VII · Vínculos y Alianzas",
        "area": "Pareja, socios, acuerdos uno a uno y espejo relacional",
        "plain_meaning": "Es el punto opuesto al Ascendente (Descendente): muestra qué buscas en relaciones comprometidas y cómo construyes acuerdos.",
        "reflection": "¿Qué cualidad admiras en tus vínculos cercanos que también refleja algo tuyo?",
        "sources": ["VAL-175", "RUD-1936"],
    },
    {
        "number": 8,
        "name": "Casa VIII · Transformación y Recursos Compartidos",
        "area": "Confianza profunda, finanzas conjuntas, crisis y renovación",
        "plain_meaning": "Aborda los intercambios profundos, el manejo de lo compartido, los duelos y la capacidad psicológica de renacer tras cambios intensos.",
        "reflection": "¿Qué ciclo ya cumplió su etapa y pide cerrarse con honestidad?",
        "sources": ["VAL-175", "GRE-1976"],
    },
    {
        "number": 9,
        "name": "Casa IX · Horizonte y Sabiduría",
        "area": "Estudios superiores, viajes largos, filosofía, ética y visión del mundo",
        "plain_meaning": "Representa la búsqueda de sentido amplio: cómo construyes tus creencias, qué te inspira a viajar o enseñar y cómo expandes tu mirada.",
        "reflection": "¿Qué idea, libro o experiencia ampliaría hoy tu manera de ver la vida?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 10,
        "name": "Casa X · Vocación y Lugar en el Mundo",
        "area": "Carrera, reputación pública, legado y dirección profesional",
        "plain_meaning": "Vinculada al Medio Cielo (MC), muestra cómo deseas contribuir públicamente y qué tipo de huella o profesión te representa.",
        "reflection": "¿Por qué aporte concreto te gustaría que te reconozcan con los años?",
        "sources": ["VAL-175", "BREN-2017", "RUD-1936"],
    },
    {
        "number": 11,
        "name": "Casa XI · Comunidad y Proyectos Futuros",
        "area": "Amistades, redes, causas colectivas y aspiraciones",
        "plain_meaning": "Habla de los grupos en los que encuentras afinidad, los amigos elegidos y los proyectos con mirada hacia el futuro.",
        "reflection": "¿Con qué comunidad o amistades sientes que tus ideas crecen mejor?",
        "sources": ["VAL-175", "LIL-1647"],
    },
    {
        "number": 12,
        "name": "Casa XII · Retiro y Mundo Interior",
        "area": "Descanso profundo, inconsciente, contemplación y procesos ocultos",
        "plain_meaning": "Es el espacio del silencio, los sueños, la compasión silenciosa y los patrones inconscientes que piden pausa para hacerse visibles.",
        "reflection": "¿Qué necesitas soltar o descansar para escuchar con claridad tu propia voz?",
        "sources": ["VAL-175", "GRE-1976"],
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
        "advice": "Observa cómo estas dos facetas actúan juntas como un solo equipo en tu vida.",
        "sources": ["PTO-150", "HAN-1976"],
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
        "advice": "Es una puerta abierta: requiere una pequeña iniciativa tuya para dar fruto.",
        "sources": ["PTO-150", "LIL-1647"],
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
        "advice": "En lugar de elegir un extremo y reprimir el otro, busca un acuerdo creativo entre ambos impulsos.",
        "sources": ["PTO-150", "HAN-1976", "GRE-1976"],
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
        "advice": "Aprovéchalo conscientemente: lo que nos sale fácil a veces se da por sentado y merece cultivarse.",
        "sources": ["PTO-150", "ARR-1975"],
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
        "advice": "Busca el punto medio consciente en lugar de oscilar de un extremo al otro.",
        "sources": ["PTO-150", "HAN-1976", "RUD-1936"],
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
        "term": "Carta Natal (o Carta Astral)",
        "category": "Fundamentos",
        "definition": (
            "Es un mapa geométrico del cielo visto desde el lugar y el minuto exacto de tu nacimiento. "
            "No predice hechos inevitables: en el enfoque moderno y humanista sirve como lenguaje simbólico "
            "de autoconocimiento."
        ),
        "sources": ["SWISS", "RUD-1936"],
    },
    {
        "term": "Eclíptica y Longitud Eclíptica",
        "category": "Astronomía",
        "definition": (
            "La eclíptica es la trayectoria aparente del Sol alrededor de la Tierra a lo largo del año "
            "(en realidad, el plano de la órbita terrestre). Se divide en 360°; cada signo ocupa exactamente 30°."
        ),
        "sources": ["SWISS", "PTO-150"],
    },
    {
        "term": "Zodíaco Tropical vs. Sidéreo",
        "category": "Escuelas",
        "definition": (
            "La astrología occidental usa el zodíaco tropical, anclado en los equinoccios (0° Aries = equinoccio de marzo). "
            "La astrología védica (Jyotish) usa el zodíaco sidéreo, alineado con las constelaciones fijas. Por la "
            "precesión de los equinoccios hoy hay ~24° de diferencia (llamada Ayanamsa), por eso tu signo védico suele desplazarse uno hacia atrás."
        ),
        "sources": ["SWISS", "PTO-150", "BPHS"],
    },
    {
        "term": "Los Tres Grandes (Sol, Luna, Ascendente)",
        "category": "Fundamentos",
        "definition": (
            "Son el punto de partida más claro para principiantes: el Sol representa el centro vital, la Luna "
            "las necesidades emocionales cotidianas y el Ascendente la manera de presentarte y encarar la vida."
        ),
        "sources": ["RUD-1936", "ARR-1975"],
    },
    {
        "term": "Ascendente (ASC)",
        "category": "Ángulos y Casas",
        "definition": (
            "Es el grado exacto del zodíaco que estaba saliendo por el horizonte este en el instante en que naciste. "
            "Cambia de signo aproximadamente cada 2 horas, por eso requiere conocer tu hora y ciudad de nacimiento."
        ),
        "sources": ["SWISS", "VAL-175", "BREN-2017"],
    },
    {
        "term": "Medio Cielo (MC)",
        "category": "Ángulos y Casas",
        "definition": (
            "Punto más alto de la eclíptica sobre el horizonte sur (en el hemisferio norte) al nacer. "
            "Se asocia tradicionalmente con la vocación, la visibilidad pública y el camino profesional."
        ),
        "sources": ["SWISS", "VAL-175", "LIL-1647"],
    },
    {
        "term": "Casas Astrológicas (Signos Enteros vs. Placidus)",
        "category": "Ángulos y Casas",
        "definition": (
            "Dividen la carta en 12 escenarios de vida (hogar, vínculos, profesión, creatividad…). "
            "En Signos Enteros (el sistema helenístico más antiguo), el signo completo del Ascendente es la Casa 1; "
            "en Placidus (muy usado desde el s. XVII), el tamaño de cada casa varía según la latitud geográfica."
        ),
        "sources": ["VAL-175", "BREN-2017", "LIL-1647"],
    },
    {
        "term": "Aspecto y Orbe",
        "category": "Interpretación",
        "definition": (
            "Un aspecto es un ángulo geométrico significativo entre dos planetas (0°, 60°, 90°, 120°, 180°). "
            "El orbe es el margen de tolerancia en grados alrededor del ángulo exacto: cuanto menor es el orbe, "
            "más nítida se considera la relación."
        ),
        "sources": ["PTO-150", "HAN-1976"],
    },
    {
        "term": "Planeta Retrógrado (℞)",
        "category": "Astronomía",
        "definition": (
            "Efecto visual de perspectiva cuando la Tierra y otro planeta se adelantan en sus órbitas y éste "
            "parece retroceder en el cielo. Ningún planeta gira realmente hacia atrás. En lectura simbólica "
            "representa una invitación a revisar, pausar o procesar hacia adentro."
        ),
        "sources": ["SWISS", "HAN-1976"],
    },
    {
        "term": "Tránsito Planetario",
        "category": "Tiempo y Ciclos",
        "definition": (
            "Relación entre la posición real de un planeta hoy en el cielo y un planeta de tu carta natal. "
            "Los planetas rápidos (Luna, Mercurio, Venus) marcan climas breves de horas o días; los lentos "
            "(Saturno, Urano, Neptuno, Plutón) acompañan procesos largos de meses o años."
        ),
        "sources": ["SWISS", "HAN-1976"],
    },
    {
        "term": "Dignidades Esenciales",
        "category": "Tradición clásica",
        "definition": (
            "Sistema antiguo (Ptolomeo, Lilly) que evalúa si un planeta se encuentra en un signo afín a su "
            "naturaleza (Domicilio o Exaltación) o en uno contrastante (Detrimento o Caída). No implica "
            "'bueno' o 'malo', sino facilidad frente a aprendizaje creativo."
        ),
        "sources": ["PTO-150", "LIL-1647"],
    },
    {
        "term": "Secta (Carta Diurna o Nocturna)",
        "category": "Tradición clásica",
        "definition": (
            "En la astrología helenística, nacer con el Sol sobre el horizonte (día) o bajo el horizonte (noche) "
            "matiza qué planetas actúan con más comodidad: en cartas diurnas destacan el Sol, Júpiter y Saturno; "
            "en cartas nocturnas, la Luna, Venus y Marte."
        ),
        "sources": ["VAL-175", "BREN-2017"],
    },
    {
        "term": "Nakshatra (Astrología Védica / Jyotish)",
        "category": "Escuelas",
        "definition": (
            "Cada una de las 27 mansiones lunares de 13°20' en las que el Jyotish divide el zodíaco sidéreo. "
            "La Nakshatra de la Luna natal es uno de los indicadores más importantes en la tradición india."
        ),
        "sources": ["BPHS", "SWISS"],
    },
    {
        "term": "BaZi (Cuatro Pilares del Destino) y Wu Xing",
        "category": "Escuelas",
        "definition": (
            "Sistema clásico chino basado en el calendario solar sexagenario (Año, Mes, Día y Hora de nacimiento). "
            "Analiza el equilibrio de los Cinco Movimientos (Madera, Fuego, Tierra, Metal, Agua) en torno al "
            "Maestro del Día (el Tronco Celeste del día de nacimiento)."
        ),
        "sources": ["BAZI-ZIPING", "SWISS"],
    },
    {
        "term": "Planetas Transpersonales: Urano, Neptuno y Plutón",
        "category": "Interpretación",
        "definition": (
            "Descubiertos con telescopio entre 1781 y 1930, no pertenecen a la astrología clásica de los siete "
            "planetas visibles. Por sus órbitas largas marcan generaciones enteras; la astrología psicológica "
            "junguiana (Liz Greene, Dane Rudhyar) los interpreta como procesos profundos de individuación, "
            "creatividad, ideales y transformación interior cuando aspectan puntos personales de la carta."
        ),
        "sources": ["GRE-1976", "RUD-1936", "SWISS"],
    },
    {
        "term": "Tarot Reflexivo y Arcanos Mayores",
        "category": "Simbolismo",
        "definition": (
            "Los 22 Arcanos Mayores de la baraja Rider-Waite-Smith (A. E. Waite y Pamela Colman Smith, 1910) "
            "condensan escenas simbólicas sobre decisiones, cambio y aprendizaje. En AstroLab Open se emplean "
            "como espejo visual para formular preguntas honestas de introspección, nunca como adivinación."
        ),
        "sources": ["WAI-1910", "RUD-1936"],
    },
    {
        "term": "Efecto Barnum / Forer y Lectura Crítica",
        "category": "Pensamiento Crítico",
        "definition": (
            "Sesgo psicológico demostrado por Bertram Forer (1949) por el cual tendemos a sentir como muy "
            "personales descripciones amplias que aplican a casi cualquiera. Por eso AstroLab Open muestra "
            "sus fuentes y ofrece un Diario con grupo de control aleatorio para que compruebes por ti mismo."
        ),
        "sources": ["EPIST-FORER"],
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
    "Capricornio": "Solsticio de diciembre: inicio del invierno en el hemisferio norte y del verano en el hemisferio sur.",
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
                "sources": resolve_sources(["PTO-150", "LIL-1647"]),
            }
    return {
        "status": "Peregrino",
        "explanation": DIGNITY_EXPLANATIONS["Peregrino"],
        "sources": resolve_sources(["LIL-1647"]),
    }


def get_glossary(query: str = "") -> list[dict]:
    items = []
    q = query.strip().lower()
    for entry in GLOSSARY:
        if q and q not in entry["term"].lower() and q not in entry["definition"].lower() and q not in entry["category"].lower():
            continue
        items.append(
            {
                **entry,
                "source_details": resolve_sources(entry["sources"]),
            }
        )
    return items


def get_atlas_catalog() -> dict:
    """Devuelve el catálogo enciclopédico permanente (12 signos, 11 planetas, 12 casas, 5 aspectos y guía en 3 pasos)."""
    from src.core.editorial_content import BEGINNER_GUIDE_STEPS, SIGN_SEASON_ESSAYS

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
    }

