# AstroLab (`astrolab.cloud.run`) — Atlas Astrológico Personal Vivo

Aplicación web personal y abierta diseñada para **personas no especialistas**, que combina **efemérides astronómicas verificables** (Swiss Ephemeris · efemérides analíticas Moshier calibradas contra NASA JPL DE404/DE431) con **explicaciones amplias en español claro y 22 fuentes primarias citadas explícitamente**.

- **Web pública en vivo:** https://astrolab.cloud.run
- **Repositorio:** https://github.com/damianleandro/astrolab

## Novedades principales (v2.0)

- **Ciudad libre con geocodificación global y coordenadas directas (`GET /api/geocodificar`):** escribe cualquier ciudad del mundo (con respaldo global Open-Meteo sin API key) o introduce directamente Latitud, Longitud y Zona horaria IANA.
- **Glosario dedicado con ejemplos cotidianos, videos verificados y Simulador Retrógrado animado:** 22 fichas profundas con videos educativos en español (`youtube-nocookie.com`), diagrama SVG orbital animado que demuestra por qué los planetas parecen retrogradar, y badges clicables (`℞ Retrógrado`, `Peregrino`, `Exaltación`…) desde tu carta natal.
- **Tarot Reflexivo ilustrado (22/22 Arcanos Mayores + Galería):** 11 láminas generadas por nuestro agente creativo con **Nano Banana 3** (`src/agents/tarot_artist_agent.py`, `00.webp`–`10.webp`) + 11 grabados vectoriales celestes a juego (`11.svg`–`21.svg`, actualizables a `.webp` ejecutando el agente con clave Paid Tier), rotación visual en cartas invertidas, *Luz y Sombra* y Galería completa (`GET /api/tarot/galeria`).
- **Calculadora de Retornos y Ciclos Vitales (`POST /api/ciclos-vitales`):** fechas exactas por bisección de tu Retorno de Saturno, Retorno de Júpiter y Retorno de Nodos Lunares.
- **Rueda Natal Bi-Wheel + Modo de Lectura Ampliada:** superpone los tránsitos reales de hoy sobre el anillo exterior de tu rueda natal y alterna entre resumen claro y explicación ampliada con historia, psicología y ejemplos.
- **Biblioteca viva de 22 fuentes primarias filtrable por epistemología:** abarca desde Claudio Ptolomeo, Doroteo de Sidón, Vettius Valens, Al-Biruni, Johannes Kepler y William Lilly hasta Dane Rudhyar, Stephen Arroyo, Robert Hand, Liz Greene, Howard Sasportas, Bernadette Brady, Demetra George, Rachel Pollack, Alejandro Jodorowsky, *BPHS*, *Ziping BaZi*, IAU/NASA y Forer/Carlson.

## Equipo de 5 agentes (`antigravity.config.yaml`)

- **`astro-redactor`**: redacción editorial profunda y las 22 fuentes primarias.
- **`astro-analista`**: rigor astronómico, cobertura bibliográfica y pensamiento crítico.
- **`astro-desarrollador`**: núcleo FastAPI/Swiss Ephemeris y frontend editorial accesible.
- **`astro-tarot-artista`**: agente `/gemini-api-dev` + Nano Banana para generar las 22 cartas del Tarot (`src/agents/tarot_artist_agent.py`).
- **`astro-arquitecto-mejoras`**: auditoría crítica de cada versión e implementación de mejoras evolutivas.

## Ejecución local y pruebas

```bash
pip install -r requirements.txt
python3 init_db.py
python3 main.py
```

```bash
pytest -v
```
