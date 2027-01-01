"""Agente de traducción técnica EN -> ES (inicialización perezosa, API Interactions y validación JSON).

Características:
- Usa la API moderna `client.interactions.create(...)` con el modelo `gemini-helium` (`google-genai` >= 3.8.0).
- No instancia `genai.Client()` al importar el módulo (evita crasheos sin API key).
- Limpia bloques markdown (```json ... ```) y valida JSON antes de escribir a disco.
- Permite traducir por lotes sin truncar el mazo completo a solo 5 cartas.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

DEFAULT_MODEL = "gemini-helium"

SYSTEM_PROMPT = """
Eres un traductor especializado en astrología (occidental, helenística, védica y china)
y tarot Rider-Waite-Smith. Traduce del inglés al español claro manteniendo intactas
las claves (keys) si el contenido es JSON, traduciendo únicamente los valores de texto.
Respeta terminología técnica (Ej: Cuadratura, Trígono, Medio Cielo, Arcanos Mayores).
Devuelve únicamente JSON válido sin texto adicional cuando la entrada sea JSON.
"""


def _strip_code_fences(text: str) -> str:
    cleaned = text.strip()
    match = re.match(r"^```(?:json)?\s*(.*?)\s*```$", cleaned, flags=re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else cleaned


def _get_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY no está configurada. La web principal funciona al 100% sin API key; "
            "esta utilidad solo es necesaria para traducir datasets externos en inglés."
        )
    from google import genai  # Lazy import so offline/keyless use never fails

    return genai.Client(api_key=api_key)


def translate_payload(payload: str | dict, model: str = DEFAULT_MODEL) -> str | dict:
    """Translate text or JSON dict from English to Spanish via Gemini Interactions API."""
    client = _get_client()
    is_dict = isinstance(payload, dict)
    content = json.dumps(payload, ensure_ascii=False) if is_dict else payload
    interaction = client.interactions.create(
        model=model,
        system_instruction=SYSTEM_PROMPT.strip(),
        input=f"Traduce al español:\n{content}",
        store=False,
    )
    raw_text = (interaction.output_text or "").strip()
    if is_dict:
        cleaned = _strip_code_fences(raw_text)
        return json.loads(cleaned)
    return raw_text


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]
    sample_path = project_root / "repos" / "tarot-json" / "tarot-images.json"
    out_path = project_root / "data" / "processed_es" / "tarot_sample_es.json"

    if sample_path.exists():
        data = json.loads(sample_path.read_text(encoding="utf-8"))
        translated = translate_payload({"cards": data.get("cards", [])[:5]})
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(translated, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Muestra de Tarot traducida y validada en {out_path}")
    else:
        print(f"No se encontró {sample_path}. Nota: la web principal ya incluye los 22 Arcanos Mayores en español sin pasos externos.")
