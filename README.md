# AstroLab — Atlas Astrológico Personal Vivo

Aplicación web personal y abierta diseñada para **personas no especialistas** que combina **efemérides astronómicas verificables** (Swiss Ephemeris · efemérides analíticas Moshier calibradas contra NASA JPL DE404/DE431) con **explicaciones claras en español y 13 fuentes primarias citadas explícitamente**.

## Funcionalidades principales

1. **Almanaque Vivo Permanente (Hoy y próximos 30 días)**: temporada solar en curso con enfoque clásico vs. moderno, fase lunar iluminada, retrogradaciones activas explicadas sin mitos, lunaciones exactas (Luna Nueva y Luna Llena), ingresos planetarios (detectando reingresos retrógrados), estaciones retrógradas/directas y aspectos del cielo hoy.
2. **Carta Natal Interactiva (Occidental Tropical)**: rueda astral SVG con glifos monocromos clicables, lectura guiada de *Los Tres Grandes* (Sol, Luna, Ascendente), Medio Cielo, dignidades esenciales clásicas (Ptolomeo / William Lilly), casas **Signos Enteros (Helenístico)** y **Placidus** (con respaldo automático en latitudes polares), balance de elementos/modalidades, secta diurna/nocturna, tránsitos personales y manejo honesto de hora desconocida.
3. **Atlas Enciclopédico Permanente**: consulta libre de los 12 signos, 11 planetas, 12 casas y 5 aspectos con contraste *Tradición Clásica vs. Astrología Psicológica Moderna*, sin necesidad de calcular una carta previa.
4. **Sinastría Educativa**: compara dos cartas o perfiles guardados con aspectos cruzados de orbe estricto, filtro de aspectos generacionales y afinidad elemental, sin porcentajes deterministas y con preguntas constructivas de diálogo.
5. **Comparador Multi-Escuela**: Astrología **Védica (Jyotish Sidéreo · Ayanamsa Lahiri + 27 Nakshatras)** y **China (BaZi · Cuatro Pilares con términos solares Jieqi + Maestro del Día + Wu Xing)**.
6. **Tarot Reflexivo**: los 22 Arcanos Mayores completos en español basados en A. E. Waite y Pamela Colman Smith (1910).
7. **Ficha Imprimible / PDF y Copiar Resumen con Citas**: hoja `@media print` editorial y exportación en Markdown con bibliografía completa.
8. **Uso Personal Privado y Diario de Verificación**: guía inicial en 3 pasos, perfiles y diario con **grupo de control aleatorio** (anti-efecto Barnum/Forer) guardados de forma privada en `localStorage` con exportación/importación JSON (y respaldo SQLite local).

## Agentes del proyecto

Configurados en [`antigravity.config.yaml`](antigravity.config.yaml):
- **`astro-redactor`**: redacción editorial clara basada en las 13 fuentes primarias.
- **`astro-analista`**: auditoría astronómica, bibliográfica, epistemológica y de privacidad.
- **`astro-desarrollador`**: desarrollo full-stack FastAPI/Swiss Ephemeris, frontend accesible y pruebas.

## Ejecución local

```bash
pip install -r requirements.txt
python3 init_db.py
uvicorn src.app.main:app --reload
```

Pruebas:

```bash
pytest -v
```

Análisis destructivo y constructivo completo en [`docs/ANALISIS_PROYECTO.md`](docs/ANALISIS_PROYECTO.md).
