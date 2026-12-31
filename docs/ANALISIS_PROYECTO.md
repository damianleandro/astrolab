# Análisis Destructivo y Constructivo — AstroLab Open

Este documento evalúa el estado original contenido en `astrolab-open.zip` (9 archivos, 8,7 KB) frente al objetivo real: **lograr una página web de uso personal para gente no especialista, con información de calidad y fuentes claras de explicación astrológica**.

---

## 1. Análisis Destructivo (Diagnóstico Crítico del Punto de Partida)

### 1.1 Brecha severa entre la promesa y el código real
El `README.md` y `antigravity.config.yaml` anunciaban un sistema multi-escuela (occidental, védica, china, tarot, quiromancia y auditoría histórica), pero el código real contenía únicamente:
- 7 longitudes eclípticas crudas en grados decimales (`0°–360°`) sin signo, sin casas, sin Ascendente, sin aspectos y sin retrogradación (`src/mcp_servers/astro_mcp_server.py`).
- Un endpoint REST mínimo (`src/app/main.py`, 24 líneas) que devolvía JSON plano y carecía por completo de interfaz web.
- Una tabla SQLite (`predicciones` en `init_db.py`) que ningún archivo leía ni escribía.
- Cero líneas implementadas de astrología védica, china o quiromancia.

### 1.2 Inaccesible para personas no especialistas
Para alguien que no estudia astrología, recibir `{"Sol": 84.05, "Luna": 344.25}` resulta indescifrable. Faltaban:
- Traducción de grados a signos, grados/minutos y una visualización gráfica de la carta natal.
- Conversión automática de ciudad + zona horaria (con horario de verano histórico) a UTC y día juliano.
- Manejo honesto de la falta de hora exacta de nacimiento (calcular un Ascendente falso al mediodía induce a error).
- Explicaciones en lenguaje claro, sin fatalismo ni jerga opaca.

### 1.3 Ausencia total de fuentes y separación epistemológica
El prototipo no citaba ninguna fuente bibliográfica ni distinguía entre:
1. **Dato astronómico verificable** (efemérides NASA JPL / Swiss Ephemeris).
2. **Tradición interpretativa histórica o psicológica** (Claudio Ptolomeo, Vettius Valens, William Lilly, Dane Rudhyar, Stephen Arroyo, Robert Hand, Liz Greene, *Brihat Parashara Hora Shastra*, *Ziping BaZi*, A. E. Waite).
3. **Pensamiento crítico** (efecto Barnum/Forer y necesidad de contraste).

### 1.4 Errores técnicos y deuda estructural detectados
1. **JSON roto en `translator_agent.py`**: volcaba `response.text` directamente en `data/processed_es/tarot_sample_es.json` sin retirar bloques markdown (```` ```json ````) ni validar JSON; además creaba `genai.Client()` al importar el módulo (rompiéndose sin `GEMINI_API_KEY`) y recortaba el mazo a 5 cartas (`[:5]`).
2. **Acoplamiento incorrecto**: `src/app/main.py` importaba funciones de `src/mcp_servers/astro_mcp_server.py`, obligando al backend web a cargar el servidor MCP.
3. **Dependencias sobredimensionadas y frágiles**: `requirements.txt` forzaba instalar `mediapipe` y `opencv-python` (~300 MB) para una quiromancia inexistente; `setup_repos.sh` clonaba 3 repositorios externos sin idempotencia ni fijación de versión, dos de los cuales (`immanuel-python`, `astro-multi`) jamás se importaban.
4. **Rutas relativas y falta de validación**: fallos al ejecutar desde otro directorio, `os.makedirs(os.path.dirname(DB_PATH))` fallaba si `DB_PATH` no incluía carpeta, y no existía validación de fechas ni pruebas automatizadas.

---

## 2. Análisis Constructivo (Qué Conservar y Cómo Hacerlo Crecer)

### 2.1 Fortalezas originales que vale la pena preservar y elevar
1. **Swiss Ephemeris (`pyswisseph`)**: base astronómica de nivel profesional, auditable y sin cajas negras.
2. **Enfoque multi-escuela**: comparar Occidental, Védica (Jyotish) y China (BaZi) es enormemente educativo si se explica *por qué* difieren (precesión de los equinoccios / términos solares *Jieqi*).
3. **Auditoría personal con grupo de control aleatorio**: idea brillante y poco común que combate el sesgo de confirmación (efecto Forer) y dignifica la experiencia personal.
4. **Servidor MCP desacoplado**: útil para seguir conectando el motor a agentes en Antigravity.

### 2.2 Arquitectura implementada para lograr el objetivo (`/goal`)
1. **Núcleo modular (`src/core/`)**:
   - `sources.py`: catálogo bibliográfico estructurado con 13 fuentes primarias y etiqueta epistemológica.
   - `cities.py`: 80 ciudades de España, Latinoamérica y el mundo con coordenadas y zonas IANA (conversión DST con `zoneinfo`).
   - `knowledge_base.py`: explicaciones accesibles, preguntas reflexivas y glosario didáctico en español con citas enlazables.
   - `astro_engine.py`: 10 planetas + Nodo Norte, retrogradaciones, fases lunares, Signos Enteros y Placidus, aspectos ptolemaicos, dignidades esenciales, balance de elementos/modalidades, secta diurna/nocturna, cielo de hoy y tránsitos personales.
   - `schools_engine.py`: Jyotish sidéreo (Ayanamsa Lahiri + 27 Nakshatras) y BaZi real (Cuatro Pilares con términos solares *Jieqi* desde Swiss Ephemeris + *Wu Xing*).
   - `tarot_data.py`: 22 Arcanos Mayores completos en español (disponibles sin depender de llamadas a APIs externas).
   - `db.py`: perfiles personales guardados + diario/auditoría con grupo de control pareado en SQLite.
2. **Web Editorial "Atlas Astronómico Personal" (`src/app/static/`)**:
   - Estética luminosa de almanaque celeste clásico (papel marfil, tinta azul noche, latón antiguo; modo nocturno cálido opcional), evitando clichés místicos oscuros.
   - **Rueda Natal SVG interactiva** acompañada de tabla semántica accesible y lectura guiada de *Los Tres Grandes*.
   - **Citas clicables** que abren ficha bibliográfica completa en un `<dialog>` nativo.
   - **Sin requisitos de API key**: 100% funcional en local, rápido, determinista y verificable.

### 2.3 Hoja de ruta futura (siguientes iteraciones recomendadas)
- **Sinastría educativa** (comparar dos perfiles guardados explicando afinidades y tensiones sin juicios absolutos).
- **Calendario de tránsitos mensuales / lunaciones** con exportación a iCal (`.ics`) para uso personal.
- **Exportación de informe personal en PDF/impresión** (`@media print` limpio de la carta y glosario).
- **Síntesis opcional asistida por LLM** claramente marcada como "comentario generado por IA" separada de las fuentes primarias.
