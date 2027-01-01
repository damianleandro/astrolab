"""Agente Artista del Tarot de AstroLab (Nano Banana / google-genai Interactions API).

Genera una baraja coherente y museográfica de los 22 Arcanos Mayores
(00 El Loco a 21 El Mundo) basada en la iconografía clásica Rider-Waite-Smith (1910),
reinterpretada en estética de Almanaque Celeste / Grabado en cobre del siglo XVIII.

Guarda cada lámina optimizada en formato WebP (480x720 px, quality=82, method=4)
en `src/app/static/img/tarot/{num:02d}.webp`.
"""

from __future__ import annotations

import argparse
import base64
import io
import os
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "src" / "app" / "static" / "img" / "tarot"
TARGET_SIZE = (480, 720)
WEBP_QUALITY = 82
WEBP_METHOD = 4

MODEL_CANDIDATES: tuple[str, ...] = (
    "gemini-nano-banana-2.1",
    "gemini-3.1-flash-lite-image",
    "gemini-nano-banana-3",
)

# None significa usar `genai.Client()` con la configuración por defecto (GEMINI_API_KEY).
ENV_KEY_CANDIDATES: tuple[str | None, ...] = (
    None,
    "GEMINI_API_KEY_2_RAW",
    "GEMINI_API_KEY_V2",
    "GEMINI_API_KEY_FUN",
)

STYLE_DIRECTIVE = (
    "18th-century celestial atlas copperplate engraving and subtle hand-tinted watercolor "
    "tarot card illustration on warm ivory parchment (#FAF7F2), fine deep navy ink linework "
    "(#1B2432), delicate antique gold leaf accents (#946326), muted terracotta (#A54632) and "
    "slate blue (#244B6E), ornate thin symmetrical engraved botanical-astronomical frame, "
    "museum printmaking quality, full-bleed vertical 2:3 composition filling the entire frame "
    "edge-to-edge without any outer tabletop or mockup shadow, NO text, NO letters, NO numbers, "
    "NO Roman numerals, NO title banner, NO neon, NO dark purple."
)

MAJOR_ARCANA_PROMPTS: tuple[dict[str, Any], ...] = (
    {
        "number": 0,
        "name": "El Loco",
        "scene": (
            "A light-hearted young traveler in a finely patterned tunic stepping gracefully toward "
            "the edge of a sunlit rocky cliff, holding a single white botanical rose in one hand "
            "and a slender wooden staff with a small tied cloth bundle resting over the shoulder, "
            "a lively small white dog leaping playfully beside their heels, distant engraved mountain "
            "peaks and a radiant antique-gold sun in the upper corner."
        ),
    },
    {
        "number": 1,
        "name": "El Mago",
        "scene": (
            "A poised Renaissance-era alchemist and scholar standing behind an engraved wooden table "
            "displaying four classical emblems: a brass chalice, a slender steel sword, a carved wooden "
            "wand, and an etched gold pentacle coin; one hand raised holding a fine brass stylus toward "
            "the sky and the other pointing calmly toward the earth, a delicate golden infinity lemniscate "
            "floating above their head, climbing terracotta roses and pale ivory lilies framing the foreground."
        ),
    },
    {
        "number": 2,
        "name": "La Suma Sacerdotisa",
        "scene": (
            "A serene robed priestess seated calmly between two fluted classical stone columns (one deep "
            "slate-navy and one pale ivory, completely blank without any carved letters), wearing a "
            "crescent-and-orb headdress and holding an uninscribed parchment scroll on her lap, a slender "
            "antique-gold crescent moon resting at her feet, behind her a richly woven botanical tapestry "
            "veil patterned with pomegranates and palm fronds overlooking tranquil moonlit water."
        ),
    },
    {
        "number": 3,
        "name": "La Emperatriz",
        "scene": (
            "A regal, serene sovereign woman wearing a flowing botanical-embroidered gown and a delicate "
            "diadem of twelve small engraved gold stars, seated gracefully on cushioned drapery amid "
            "golden stalks of ripe wheat, a winding clear stream and tall cypress trees in the distance, "
            "a brass heart-shaped shield bearing the astronomical symbol of Venus resting beside her seat."
        ),
    },
    {
        "number": 4,
        "name": "El Emperador",
        "scene": (
            "A dignified bearded monarch seated upright upon a massive carved stone throne decorated with "
            "four sculpted ram heads, draped in a muted terracotta mantle over finely crosshatched steel "
            "armor, holding a brass ankh scepter in one hand and an engraved celestial orb in the other, "
            "austere etched mountain ranges and a calm warm sky rising behind the throne."
        ),
    },
    {
        "number": 5,
        "name": "El Hierofante",
        "scene": (
            "A wise traditional sage seated between two carved limestone pillars wearing an ornate "
            "three-tiered crown and ceremonial slate-blue and terracotta vestments, holding a tall "
            "triple-cross brass staff in one hand and raising the other in a serene teaching gesture, "
            "two crossed antique-gold keys resting on the stone steps below where two attentive scholars "
            "kneel in quiet study."
        ),
    },
    {
        "number": 6,
        "name": "Los Enamorados",
        "scene": (
            "Two harmonious classical figures standing calmly in a lush engraved botanical garden under "
            "a radiant antique-gold sun; behind one stands a fruit-laden apple tree entwined by a subtle "
            "serpent and behind the other a stylized tree of twelve delicate golden flames, while a "
            "serene winged celestial figure emerges above from symmetrical engraved clouds with arms "
            "extended in blessing."
        ),
    },
    {
        "number": 7,
        "name": "El Carro",
        "scene": (
            "A resolute charioteer in etched crescent-shoulder armor standing tall inside a carved stone "
            "chariot crowned by a starry slate-blue celestial canopy, holding a brass command wand without "
            "physical reins, drawn by two noble seated sphinxes—one pale ivory parchment and one deep "
            "navy ink—with the spires and walls of a classical astronomical city across a river behind."
        ),
    },
    {
        "number": 8,
        "name": "La Fuerza",
        "scene": (
            "A composed, graceful woman in a flowing ivory gown adorned with a wreath of wildflowers and "
            "leaves, gently and compassionately resting her hands upon the mane and jaws of a noble "
            "tame terracotta-gold lion in a peaceful rolling meadow, a delicate golden infinity lemniscate "
            "floating serenely above her head against distant soft hills."
        ),
    },
    {
        "number": 9,
        "name": "El Ermitaño",
        "scene": (
            "A contemplative hooded sage in a long slate-blue cloak standing quietly atop a craggy "
            "mountain ridge beneath a finely stippled twilight sky, leaning with one hand on a tall "
            "wooden staff and raising an antique brass lantern enclosing a glowing six-pointed gold star "
            "that casts warm rays over the rocky path ahead."
        ),
    },
    {
        "number": 10,
        "name": "La Rueda de la Fortuna",
        "scene": (
            "An intricate 18th-century astronomical brass wheel and concentric armillary rings floating "
            "in the center of engraved clouds, ornamented strictly with pure geometric arcs, compass "
            "spokes, and abstract celestial dots (strictly no readable letters or words), crowned by a "
            "poised sphinx holding a small sword, flanked by a sinuous serpent descending and a jackal-like "
            "guardian ascending, with four winged classical zodiac emblems (angel, eagle, lion, bull) "
            "quietly nestled in the four corners."
        ),
    },
    {
        "number": 11,
        "name": "La Justicia",
        "scene": (
            "A poised crowned allegorical figure seated symmetrically on a stone bench between two "
            "classical pillars and a neatly drawn muted terracotta curtain, holding a straight upright "
            "double-edged steel sword in the right hand and a perfectly level antique-brass balance scale "
            "in the left hand, radiating calm impartiality."
        ),
    },
    {
        "number": 12,
        "name": "El Colgado",
        "scene": (
            "A tranquil contemplative figure suspended upside down by one ankle from a living T-shaped "
            "wooden bough sprouting delicate botanical leaves, the free leg bent calmly behind the knee "
            "and hands tucked peacefully behind the back, wearing slate-blue and terracotta garments, "
            "with a luminous engraved antique-gold sunburst halo radiating around the serene head."
        ),
    },
    {
        "number": 13,
        "name": "La Muerte",
        "scene": (
            "A dignified 18th-century allegorical engraving of a skeletal knight in finely etched deep-navy "
            "plate armor riding a noble pale ivory steed along a winding riverbank, holding a dark slate "
            "banner embroidered with a five-petaled white mystic rose, while on the calm horizon a radiant "
            "golden sun rises peacefully between two distant stone watchtowers, symbolizing quiet renewal."
        ),
    },
    {
        "number": 14,
        "name": "La Templanza",
        "scene": (
            "A serene winged celestial figure draped in ivory robes standing harmoniously with one bare "
            "foot on grassy earth and the other in a clear shallow pool, gracefully pouring a shimmering "
            "ribbon of water diagonally between two engraved brass chalices, blooming irises beside the "
            "water's edge, and a winding mountain path leading toward a glowing golden dawn."
        ),
    },
    {
        "number": 15,
        "name": "El Diablo",
        "scene": (
            "A classical 18th-century allegorical copperplate engraving of a dramatic horned, bat-winged "
            "shadow figure perched atop a carved stone plinth holding a lowered brass torch, with two "
            "standing classical figures below wearing noticeably loose, oversized brass chains around "
            "their necks that could easily be slipped off, rendered in rich deep-navy crosshatching with "
            "warm terracotta and antique-gold highlights."
        ),
    },
    {
        "number": 16,
        "name": "La Torre",
        "scene": (
            "A tall cylindrical stone tower built atop a rugged coastal crag struck sharply at its ornate "
            "brass crown by a jagged golden lightning bolt descending from swirling engraved storm clouds, "
            "sparks and loose masonry scattering into the air as two small figures tumble into the "
            "dramatic crosshatched sky, evoking sudden illumination."
        ),
    },
    {
        "number": 17,
        "name": "La Estrella",
        "scene": (
            "A graceful classically draped figure kneeling peacefully beside a tranquil reflective pool "
            "under a luminous night sky, gently pouring clear water from two terracotta amphorae—one "
            "stream into the pond and one onto the flowering bank—while overhead shines one large radiant "
            "eight-pointed antique-gold star surrounded by seven smaller engraved stars and a delicate "
            "ibis perched in a distant tree."
        ),
    },
    {
        "number": 18,
        "name": "La Luna",
        "scene": (
            "A large engraved full moon enclosing a gentle classical crescent profile suspended in a "
            "slate-blue twilight sky between two symmetrical stone watchtowers, fine golden droplets "
            "drifting downward, a winding path stretching from a calm foreground pond where a small "
            "crayfish emerges, flanked by a faithful hound and a wild wolf gazing quietly upward."
        ),
    },
    {
        "number": 19,
        "name": "El Sol",
        "scene": (
            "A magnificent radiant antique-gold sun with alternating straight and wavy engraved rays "
            "shining warmly over a low limestone garden wall crowned with tall blooming sunflowers, "
            "in the foreground a joyful child riding a gentle pale ivory pony with outstretched arms "
            "and a billowing muted terracotta silk banner."
        ),
    },
    {
        "number": 20,
        "name": "El Juicio",
        "scene": (
            "A majestic winged celestial herald emerging from symmetrical engraved clouds in the upper "
            "sky, sounding a long antique-brass trumpet draped with a crisp cross-patterned banner, "
            "while below tranquil classical figures rise with open welcoming arms from stone vessels "
            "floating on calm slate-blue sea waves before distant sunlit snow peaks."
        ),
    },
    {
        "number": 21,
        "name": "El Mundo",
        "scene": (
            "A graceful victorious dancing figure wrapped in a flowing muted terracotta and slate-blue "
            "silk sash, holding a slender wooden wand in each hand at the center of a symmetrical oval "
            "botanical laurel wreath bound with antique-gold ribbons, framed in the four corners by "
            "delicate engraved emblems of the four fixed zodiacal signs (winged angel, eagle, lion, bull) "
            "amid soft celestial clouds."
        ),
    },
)


@dataclass(frozen=True)
class AuthModelCandidate:
    env_var: str | None  # None -> default genai.Client()
    model: str

    @property
    def label(self) -> str:
        key_label = "GEMINI_API_KEY (default)" if self.env_var is None else self.env_var
        return f"{self.model} via {key_label}"


def build_prompt(card: dict[str, Any]) -> str:
    """Construye el prompt final unificado para una lámina de Arcano Mayor."""
    return (
        f"Tarot Major Arcana illustration representing the archetype '{card['name']}'. "
        f"Scene composition: {card['scene']} "
        f"Art direction: {STYLE_DIRECTIVE}"
    )


def _create_client(env_var: str | None):
    """Crea un cliente google-genai sin exponer ni registrar nunca la clave."""
    from google import genai

    http_opts = {"timeout": 60_000, "retry_options": {"attempts": 1}}
    if env_var is None:
        return genai.Client(http_options=http_opts)
    api_key = os.environ.get(env_var)
    if not api_key:
        raise RuntimeError(f"Variable de entorno {env_var} no disponible.")
    return genai.Client(api_key=api_key, http_options=http_opts)


def _available_candidates(preferred_model: str | None = None) -> list[AuthModelCandidate]:
    """Construye la lista ordenada de combinaciones (clave, modelo) disponibles."""
    models: list[str] = list(MODEL_CANDIDATES)
    if preferred_model:
        models = [preferred_model] + [m for m in models if m != preferred_model]

    env_vars: list[str | None] = []
    for var in ENV_KEY_CANDIDATES:
        if var is None:
            env_vars.append(None)
        elif os.environ.get(var):
            env_vars.append(var)

    # Prioriza el modelo principal probando primero default y luego claves de respaldo,
    # antes de descender al siguiente modelo Nano Banana.
    candidates: list[AuthModelCandidate] = []
    for model in models:
        for var in env_vars:
            candidates.append(AuthModelCandidate(env_var=var, model=model))
    return candidates


def _is_valid_webp(path: Path) -> bool:
    """Verifica que el archivo exista, no esté vacío y sea un WebP válido de 480x720."""
    if not path.exists() or path.stat().st_size < 1024:
        return False
    try:
        with Image.open(path) as img:
            img.verify()
        with Image.open(path) as img:
            return img.format == "WEBP" and img.size == TARGET_SIZE
    except Exception:
        return False


def _extract_image_bytes(interaction: Any) -> bytes:
    """Extrae los bytes de imagen desde `interaction.output_image` o `interaction.steps`."""
    out_img = getattr(interaction, "output_image", None)
    data = getattr(out_img, "data", None) if out_img is not None else None

    if data is None:
        for step in getattr(interaction, "steps", None) or []:
            if getattr(step, "type", None) != "model_output":
                continue
            for item in getattr(step, "content", None) or []:
                if getattr(item, "type", None) == "image" and getattr(item, "data", None):
                    data = item.data
                    break
            if data is not None:
                break

    if data is None:
        raise RuntimeError("La respuesta de Nano Banana no incluyó ninguna imagen.")
    if isinstance(data, bytes):
        return data
    if isinstance(data, str):
        return base64.b64decode(data)
    raise RuntimeError(f"Formato inesperado de imagen: {type(data)!r}")


def _save_optimized_webp(raw_bytes: bytes, dest_path: Path) -> int:
    """Redimensiona con recorte centrado a 480x720 px y guarda como WebP atómicamente."""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(io.BytesIO(raw_bytes)) as img:
        rgb = img.convert("RGB")
        fitted = ImageOps.fit(rgb, TARGET_SIZE, method=Image.Resampling.LANCZOS)
        tmp_path = dest_path.with_suffix(".webp.tmp")
        fitted.save(
            tmp_path,
            format="WEBP",
            quality=WEBP_QUALITY,
            method=WEBP_METHOD,
        )
        os.replace(tmp_path, dest_path)
    return dest_path.stat().st_size


def _is_auth_or_quota_error(exc: Exception) -> bool:
    """Detecta errores de autenticación, permisos, cuota o modelo no disponible."""
    msg = str(exc).lower()
    markers = (
        "401",
        "403",
        "404",
        "429",
        "api key",
        "api_key",
        "unauthenticated",
        "permission_denied",
        "permission denied",
        "resource_exhausted",
        "quota",
        "rate limit",
        "not found",
        "paid tier",
        "billing",
    )
    return any(marker in msg for marker in markers)


def _generate_one_raw(candidate: AuthModelCandidate, prompt: str) -> bytes:
    """Invoca client.interactions.create con Nano Banana en proporción 2:3 (1K)."""
    client = _create_client(candidate.env_var)
    interaction = client.interactions.create(
        model=candidate.model,
        input=prompt,
        response_format={
            "type": "image",
            "aspect_ratio": "2:3",
            "image_size": "1K",
        },
    )
    return _extract_image_bytes(interaction)


def _sanitize_error(exc: Exception) -> str:
    """Resumen breve del error asegurando que nunca se filtren secretos."""
    text = f"{type(exc).__name__}: {exc}"
    return text[:260].replace("\n", " ")


class CandidatePool:
    """Administra el candidato activo (clave + modelo) con failover seguro entre hilos."""

    def __init__(self, candidates: list[AuthModelCandidate]):
        if not candidates:
            raise RuntimeError("No hay credenciales ni modelos Nano Banana configurados.")
        self._candidates = candidates
        self._idx = 0
        self._lock = threading.Lock()

    def current(self) -> AuthModelCandidate:
        with self._lock:
            return self._candidates[self._idx]

    def advance_from(self, failed: AuthModelCandidate) -> AuthModelCandidate | None:
        with self._lock:
            if self._candidates[self._idx] == failed:
                if self._idx + 1 < len(self._candidates):
                    self._idx += 1
                    return self._candidates[self._idx]
                return None
            return self._candidates[self._idx]


    def __len__(self) -> int:
        return len(self._candidates)


def generate_card(
    card: dict[str, Any],
    pool: CandidatePool,
    output_dir: Path = OUTPUT_DIR,
    force: bool = False,
    max_attempts: int | None = None,
) -> dict[str, Any]:
    """Genera (o reutiliza si ya existe y es válida) una carta individual."""
    num = int(card["number"])
    dest = output_dir / f"{num:02d}.webp"

    if not force and _is_valid_webp(dest):
        return {
            "number": num,
            "name": card["name"],
            "status": "skipped",
            "bytes": dest.stat().st_size,
            "model": "cached",
        }

    prompt = build_prompt(card)
    last_error = "error desconocido"
    transient_retries_on_current = 0
    attempts_limit = max_attempts if max_attempts is not None else max(16, len(pool) * 2 + 4)

    for attempt in range(1, attempts_limit + 1):
        candidate = pool.current()
        try:
            raw = _generate_one_raw(candidate, prompt)
            size = _save_optimized_webp(raw, dest)
            return {
                "number": num,
                "name": card["name"],
                "status": "generated",
                "bytes": size,
                "model": candidate.model,
                "candidate_label": candidate.label,
            }
        except Exception as exc:
            last_error = _sanitize_error(exc)
            is_quota_or_auth = _is_auth_or_quota_error(exc)
            is_rate_limit = "429" in last_error or "resource_exhausted" in last_error.lower()

            # Ante un 429 transitorio, reintenta brevemente antes de rotar clave/modelo.
            if is_rate_limit and transient_retries_on_current < 1:
                transient_retries_on_current += 1
                backoff = 2.0 + random.uniform(0.5, 2.0)
                time.sleep(backoff)
                continue

            if is_quota_or_auth:
                nxt = pool.advance_from(candidate)
                if nxt is not None:
                    transient_retries_on_current = 0
                    print(
                        f"  [fallback] Carta {num:02d}: {candidate.label} falló ({last_error}) -> probando {nxt.label}",
                        flush=True,
                    )
                    time.sleep(0.5)
                    continue
                if "api_key_invalid" in last_error.lower() or "limit: 0" in last_error.lower():
                    break

            if attempt < attempts_limit:
                backoff = min(12.0, (1.8 ** min(attempt, 6)) + random.uniform(0.2, 1.2))
                time.sleep(backoff)

    raise RuntimeError(f"No se pudo generar carta {num:02d} ({card['name']}): {last_error}")


def generate_deck(
    output_dir: Path = OUTPUT_DIR,
    max_workers: int = 4,
    force: bool = False,
    preferred_model: str | None = None,
    only_numbers: set[int] | None = None,
) -> dict[str, Any]:
    """Genera el mazo completo de los 22 Arcanos Mayores en paralelo."""
    output_dir.mkdir(parents=True, exist_ok=True)
    cards = [
        c for c in MAJOR_ARCANA_PROMPTS if only_numbers is None or int(c["number"]) in only_numbers
    ]

    pending = [
        c for c in cards if force or not _is_valid_webp(output_dir / f"{int(c['number']):02d}.webp")
    ]
    results: list[dict[str, Any]] = []

    for c in cards:
        if c not in pending:
            dest = output_dir / f"{int(c['number']):02d}.webp"
            results.append(
                {
                    "number": int(c["number"]),
                    "name": c["name"],
                    "status": "skipped",
                    "bytes": dest.stat().st_size,
                    "model": "cached",
                }
            )

    if pending:
        candidates = _available_candidates(preferred_model=preferred_model)
        pool = CandidatePool(candidates)

        # Calienta/valida la credencial y modelo con la primera carta pendiente
        # antes de abrir paralelismo, evitando fallos duplicados en ráfaga.
        first_card = pending[0]
        print(
            f"[tarot-artist] Iniciando mazo ({len(pending)} cartas pendientes, "
            f"candidato inicial: {pool.current().label})...",
            flush=True,
        )
        first_res = generate_card(first_card, pool=pool, output_dir=output_dir, force=force)
        results.append(first_res)
        print(
            f"  [ok] {first_res['number']:02d}.webp ({first_res['name']}) — "
            f"{first_res['bytes'] / 1024:.1f} KB [{first_res['model']}]",
            flush=True,
        )

        remaining = pending[1:]
        if remaining:
            with ThreadPoolExecutor(max_workers=max(1, max_workers)) as executor:
                future_map = {
                    executor.submit(
                        generate_card, card, pool, output_dir, force
                    ): card
                    for card in remaining
                }
                for future in as_completed(future_map):
                    res = future.result()
                    results.append(res)
                    print(
                        f"  [ok] {res['number']:02d}.webp ({res['name']}) — "
                        f"{res['bytes'] / 1024:.1f} KB [{res['model']}]",
                        flush=True,
                    )

    results.sort(key=lambda r: r["number"])

    total_bytes = 0
    valid_count = 0
    models_used: set[str] = set()
    for c in MAJOR_ARCANA_PROMPTS:
        p = output_dir / f"{int(c['number']):02d}.webp"
        if _is_valid_webp(p):
            valid_count += 1
            total_bytes += p.stat().st_size
    for r in results:
        if r.get("model") and r["model"] != "cached":
            models_used.add(str(r["model"]))

    return {
        "output_dir": str(output_dir),
        "valid_cards": valid_count,
        "expected_cards": len(MAJOR_ARCANA_PROMPTS),
        "total_bytes": total_bytes,
        "total_mb": round(total_bytes / (1024 * 1024), 3),
        "models_used": sorted(models_used),
        "results": results,
    }


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera las 22 láminas WebP de los Arcanos Mayores de AstroLab con Nano Banana."
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Número de hilos en paralelo (por defecto: 4).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Regenera las cartas incluso si ya existen y son válidas.",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Modelo Nano Banana preferido (por defecto prueba gemini-nano-banana-2.1).",
    )
    parser.add_argument(
        "--cards",
        type=str,
        default=None,
        help="Lista separada por comas de números de carta a generar (ej: 0,1,2).",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    only_numbers = None
    if args.cards:
        only_numbers = {int(x.strip()) for x in args.cards.split(",") if x.strip()}

    summary = generate_deck(
        output_dir=OUTPUT_DIR,
        max_workers=args.workers,
        force=args.force,
        preferred_model=args.model,
        only_numbers=only_numbers,
    )
    print(
        f"\n[tarot-artist] Completado: {summary['valid_cards']}/{summary['expected_cards']} "
        f"cartas válidas en {summary['output_dir']} "
        f"(total: {summary['total_mb']:.2f} MB / {summary['total_bytes']} bytes; "
        f"modelos: {', '.join(summary['models_used']) or 'cached'}).",
        flush=True,
    )
    if summary["valid_cards"] != summary["expected_cards"] and only_numbers is None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
