"""Servidor MCP de AstroLab Open desacoplado del backend web.

Expone herramientas verificables basadas en Swiss Ephemeris (`src.core.astro_engine`),
escuelas védica/china (`src.core.schools_engine`), tarot en español (`src.core.tarot_data`)
y catálogo de fuentes primarias (`src.core.sources`).
"""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from src.core.astro_engine import calculate_natal_chart, calculate_sky_today
from src.core.schools_engine import calculate_chinese_bazi, calculate_vedic_jyotish
from src.core.sources import list_sources
from src.core.tarot_data import draw_tarot

mcp = FastMCP("astro-engine")


@mcp.tool()
def calcular_carta_natal(
    fecha: str,
    hora: str = "12:00",
    lat: float = 40.4168,
    lon: float = -3.7038,
    timezone: str = "Europe/Madrid",
    sistema_casas: str = "whole_sign",
    hora_desconocida: bool = False,
) -> dict:
    """Calcula una carta natal occidental completa con Swiss Ephemeris, explicaciones en español y fuentes."""
    return calculate_natal_chart(
        date_str=fecha,
        time_str=hora,
        lat=lat,
        lon=lon,
        tz_name=timezone,
        house_system=sistema_casas,
        time_unknown=hora_desconocida,
    )


@mcp.tool()
def calcular_multi_escuela(
    fecha: str,
    hora: str = "12:00",
    lat: float = 40.4168,
    lon: float = -3.7038,
    timezone: str = "Europe/Madrid",
    hora_desconocida: bool = False,
) -> dict:
    """Calcula las correspondencias en Astrología Védica (Jyotish Lahiri) y China (BaZi Cuatro Pilares)."""
    return {
        "vedica": calculate_vedic_jyotish(fecha, hora, lat, lon, timezone, hora_desconocida),
        "china_bazi": calculate_chinese_bazi(fecha, hora, timezone, hora_desconocida),
    }


@mcp.tool()
def obtener_cielo_actual(timezone: str = "Europe/Madrid") -> dict:
    """Devuelve las posiciones planetarias actuales, retrogradaciones y fase lunar."""
    return calculate_sky_today(tz_name=timezone)


@mcp.tool()
def tirar_tarot(cantidad: int = 3, permitir_invertidas: bool = True) -> dict:
    """Realiza una tirada reflexiva de Arcanos Mayores en español con fuentes iconográficas claras."""
    return draw_tarot(count=cantidad, allow_reversed=permitir_invertidas)


@mcp.tool()
def listar_fuentes_bibliograficas() -> list[dict]:
    """Devuelve el catálogo completo de fuentes astronómicas y tradiciones astrológicas citadas."""
    return list_sources()


if __name__ == "__main__":
    mcp.run()
