"""Catálogo integrado de ciudades (España, Latinoamérica y principales capitales mundiales)
con coordenadas exactas y zonas horarias IANA para que cualquier persona no especialista
pueda calcular su carta sin buscar manualmente latitud, longitud ni cambios de horario (DST).
"""

from __future__ import annotations

import unicodedata

CITIES: list[dict] = [
    # España
    {"name": "Madrid", "country": "España", "lat": 40.4168, "lon": -3.7038, "tz": "Europe/Madrid"},
    {"name": "Barcelona", "country": "España", "lat": 41.3874, "lon": 2.1686, "tz": "Europe/Madrid"},
    {"name": "Valencia", "country": "España", "lat": 39.4699, "lon": -0.3763, "tz": "Europe/Madrid"},
    {"name": "Sevilla", "country": "España", "lat": 37.3891, "lon": -5.9845, "tz": "Europe/Madrid"},
    {"name": "Bilbao", "country": "España", "lat": 43.2630, "lon": -2.9350, "tz": "Europe/Madrid"},
    {"name": "Málaga", "country": "España", "lat": 36.7213, "lon": -4.4214, "tz": "Europe/Madrid"},
    {"name": "Zaragoza", "country": "España", "lat": 41.6488, "lon": -0.8891, "tz": "Europe/Madrid"},
    {"name": "Granada", "country": "España", "lat": 37.1773, "lon": -3.5986, "tz": "Europe/Madrid"},
    {"name": "Alicante", "country": "España", "lat": 38.3452, "lon": -0.4810, "tz": "Europe/Madrid"},
    {"name": "Murcia", "country": "España", "lat": 37.9922, "lon": -1.1307, "tz": "Europe/Madrid"},
    {"name": "Palma de Mallorca", "country": "España", "lat": 39.5696, "lon": 2.6502, "tz": "Europe/Madrid"},
    {"name": "Las Palmas de Gran Canaria", "country": "España", "lat": 28.1235, "lon": -15.4363, "tz": "Atlantic/Canary"},
    {"name": "Santa Cruz de Tenerife", "country": "España", "lat": 28.4636, "lon": -16.2518, "tz": "Atlantic/Canary"},
    {"name": "Santiago de Compostela", "country": "España", "lat": 42.8782, "lon": -8.5448, "tz": "Europe/Madrid"},
    {"name": "A Coruña", "country": "España", "lat": 43.3623, "lon": -8.4115, "tz": "Europe/Madrid"},
    {"name": "San Sebastián", "country": "España", "lat": 43.3183, "lon": -1.9812, "tz": "Europe/Madrid"},
    {"name": "Valladolid", "country": "España", "lat": 41.6523, "lon": -4.7245, "tz": "Europe/Madrid"},
    {"name": "Salamanca", "country": "España", "lat": 40.9701, "lon": -5.6635, "tz": "Europe/Madrid"},
    {"name": "Córdoba (España)", "country": "España", "lat": 37.8882, "lon": -4.7794, "tz": "Europe/Madrid"},
    {"name": "Gijón", "country": "España", "lat": 43.5322, "lon": -5.6611, "tz": "Europe/Madrid"},
    {"name": "Pamplona", "country": "España", "lat": 42.8125, "lon": -1.6458, "tz": "Europe/Madrid"},
    # Argentina & Uruguay
    {"name": "Buenos Aires", "country": "Argentina", "lat": -34.6037, "lon": -58.3816, "tz": "America/Argentina/Buenos_Aires"},
    {"name": "Córdoba (Argentina)", "country": "Argentina", "lat": -31.4201, "lon": -64.1888, "tz": "America/Argentina/Cordoba"},
    {"name": "Rosario", "country": "Argentina", "lat": -32.9442, "lon": -60.6505, "tz": "America/Argentina/Buenos_Aires"},
    {"name": "Mendoza", "country": "Argentina", "lat": -32.8895, "lon": -68.8458, "tz": "America/Argentina/Mendoza"},
    {"name": "La Plata", "country": "Argentina", "lat": -34.9205, "lon": -57.9536, "tz": "America/Argentina/Buenos_Aires"},
    {"name": "Mar del Plata", "country": "Argentina", "lat": -38.0055, "lon": -57.5426, "tz": "America/Argentina/Buenos_Aires"},
    {"name": "Salta", "country": "Argentina", "lat": -24.7821, "lon": -65.4232, "tz": "America/Argentina/Salta"},
    {"name": "Tucumán", "country": "Argentina", "lat": -26.8083, "lon": -65.2176, "tz": "America/Argentina/Tucuman"},
    {"name": "Bariloche", "country": "Argentina", "lat": -41.1335, "lon": -71.3103, "tz": "America/Argentina/Buenos_Aires"},
    {"name": "Montevideo", "country": "Uruguay", "lat": -34.9011, "lon": -56.1645, "tz": "America/Montevideo"},
    # México
    {"name": "Ciudad de México", "country": "México", "lat": 19.4326, "lon": -99.1332, "tz": "America/Mexico_City"},
    {"name": "Guadalajara", "country": "México", "lat": 20.6597, "lon": -103.3496, "tz": "America/Mexico_City"},
    {"name": "Monterrey", "country": "México", "lat": 25.6866, "lon": -100.3161, "tz": "America/Monterrey"},
    {"name": "Puebla", "country": "México", "lat": 19.0414, "lon": -98.2063, "tz": "America/Mexico_City"},
    {"name": "Mérida", "country": "México", "lat": 20.9674, "lon": -89.5926, "tz": "America/Merida"},
    {"name": "Tijuana", "country": "México", "lat": 32.5149, "lon": -117.0382, "tz": "America/Tijuana"},
    {"name": "Cancún", "country": "México", "lat": 21.1619, "lon": -86.8515, "tz": "America/Cancun"},
    # Colombia, Chile, Perú, Ecuador, Venezuela, Bolivia, Paraguay, Centroamérica & Caribe
    {"name": "Bogotá", "country": "Colombia", "lat": 4.7110, "lon": -74.0721, "tz": "America/Bogota"},
    {"name": "Medellín", "country": "Colombia", "lat": 6.2476, "lon": -75.5658, "tz": "America/Bogota"},
    {"name": "Cali", "country": "Colombia", "lat": 3.4516, "lon": -76.5320, "tz": "America/Bogota"},
    {"name": "Barranquilla", "country": "Colombia", "lat": 10.9685, "lon": -74.7813, "tz": "America/Bogota"},
    {"name": "Santiago", "country": "Chile", "lat": -33.4489, "lon": -70.6693, "tz": "America/Santiago"},
    {"name": "Valparaíso", "country": "Chile", "lat": -33.0472, "lon": -71.6127, "tz": "America/Santiago"},
    {"name": "Lima", "country": "Perú", "lat": -12.0464, "lon": -77.0428, "tz": "America/Lima"},
    {"name": "Cusco", "country": "Perú", "lat": -13.5319, "lon": -71.9675, "tz": "America/Lima"},
    {"name": "Arequipa", "country": "Perú", "lat": -16.4090, "lon": -71.5375, "tz": "America/Lima"},
    {"name": "Quito", "country": "Ecuador", "lat": -0.1807, "lon": -78.4678, "tz": "America/Guayaquil"},
    {"name": "Guayaquil", "country": "Ecuador", "lat": -2.1894, "lon": -79.8891, "tz": "America/Guayaquil"},
    {"name": "Caracas", "country": "Venezuela", "lat": 10.4806, "lon": -66.9036, "tz": "America/Caracas"},
    {"name": "La Paz", "country": "Bolivia", "lat": -16.4897, "lon": -68.1193, "tz": "America/La_Paz"},
    {"name": "Asunción", "country": "Paraguay", "lat": -25.2637, "lon": -57.5759, "tz": "America/Asuncion"},
    {"name": "San José", "country": "Costa Rica", "lat": 9.9281, "lon": -84.0907, "tz": "America/Costa_Rica"},
    {"name": "Ciudad de Panamá", "country": "Panamá", "lat": 8.9824, "lon": -79.5199, "tz": "America/Panama"},
    {"name": "Ciudad de Guatemala", "country": "Guatemala", "lat": 14.6349, "lon": -90.5069, "tz": "America/Guatemala"},
    {"name": "Santo Domingo", "country": "República Dominicana", "lat": 18.4861, "lon": -69.9312, "tz": "America/Santo_Domingo"},
    {"name": "San Juan", "country": "Puerto Rico", "lat": 18.4655, "lon": -66.1057, "tz": "America/Puerto_Rico"},
    {"name": "La Habana", "country": "Cuba", "lat": 23.1136, "lon": -82.3666, "tz": "America/Havana"},
    {"name": "São Paulo", "country": "Brasil", "lat": -23.5505, "lon": -46.6333, "tz": "America/Sao_Paulo"},
    {"name": "Río de Janeiro", "country": "Brasil", "lat": -22.9068, "lon": -43.1729, "tz": "America/Sao_Paulo"},
    # Norteamérica, Europa y Mundo
    {"name": "Nueva York", "country": "Estados Unidos", "lat": 40.7128, "lon": -74.0060, "tz": "America/New_York"},
    {"name": "Miami", "country": "Estados Unidos", "lat": 25.7617, "lon": -80.1918, "tz": "America/New_York"},
    {"name": "Los Ángeles", "country": "Estados Unidos", "lat": 34.0522, "lon": -118.2437, "tz": "America/Los_Angeles"},
    {"name": "San Francisco", "country": "Estados Unidos", "lat": 37.7749, "lon": -122.4194, "tz": "America/Los_Angeles"},
    {"name": "Chicago", "country": "Estados Unidos", "lat": 41.8781, "lon": -87.6298, "tz": "America/Chicago"},
    {"name": "Toronto", "country": "Canadá", "lat": 43.6532, "lon": -79.3832, "tz": "America/Toronto"},
    {"name": "Londres", "country": "Reino Unido", "lat": 51.5072, "lon": -0.1276, "tz": "Europe/London"},
    {"name": "París", "country": "Francia", "lat": 48.8566, "lon": 2.3522, "tz": "Europe/Paris"},
    {"name": "Roma", "country": "Italia", "lat": 41.9028, "lon": 12.4964, "tz": "Europe/Rome"},
    {"name": "Milán", "country": "Italia", "lat": 45.4642, "lon": 9.1900, "tz": "Europe/Rome"},
    {"name": "Lisboa", "country": "Portugal", "lat": 38.7223, "lon": -9.1393, "tz": "Europe/Lisbon"},
    {"name": "Oporto", "country": "Portugal", "lat": 41.1579, "lon": -8.6291, "tz": "Europe/Lisbon"},
    {"name": "Berlín", "country": "Alemania", "lat": 52.5200, "lon": 13.4050, "tz": "Europe/Berlin"},
    {"name": "Ámsterdam", "country": "Países Bajos", "lat": 52.3676, "lon": 4.9041, "tz": "Europe/Amsterdam"},
    {"name": "Zúrich", "country": "Suiza", "lat": 47.3769, "lon": 8.5417, "tz": "Europe/Zurich"},
    {"name": "Atenas", "country": "Grecia", "lat": 37.9838, "lon": 23.7275, "tz": "Europe/Athens"},
    {"name": "Tokio", "country": "Japón", "lat": 35.6762, "lon": 139.6503, "tz": "Asia/Tokyo"},
    {"name": "Pekín", "country": "China", "lat": 39.9042, "lon": 116.4074, "tz": "Asia/Shanghai"},
    {"name": "Nueva Delhi", "country": "India", "lat": 28.6139, "lon": 77.2090, "tz": "Asia/Kolkata"},
    {"name": "Sídney", "country": "Australia", "lat": -33.8688, "lon": 151.2093, "tz": "Australia/Sydney"},
]


def _normalize(text: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFD", text.lower().strip())
        if unicodedata.category(ch) != "Mn"
    )


def search_cities(query: str = "", limit: int = 15) -> list[dict]:
    """Search built-in cities by name or country (accent-insensitive)."""
    if not query.strip():
        return CITIES[:limit]
    q = _normalize(query)
    scored: list[tuple[int, dict]] = []
    for city in CITIES:
        name_norm = _normalize(city["name"])
        country_norm = _normalize(city["country"])
        if name_norm.startswith(q):
            scored.append((0, city))
        elif q in name_norm:
            scored.append((1, city))
        elif q in country_norm:
            scored.append((2, city))
    scored.sort(key=lambda item: (item[0], item[1]["name"]))
    return [c for _, c in scored[:limit]]


def find_city(name: str) -> dict | None:
    """Exact or close lookup of a city by 'City' or 'City, Country'."""
    raw = (name or "").strip()
    if not raw:
        return None
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    target = _normalize(parts[0])
    country_hint = _normalize(parts[1]) if len(parts) > 1 else ""

    exact_matches = [c for c in CITIES if _normalize(c["name"]) == target]
    if exact_matches:
        if country_hint:
            for c in exact_matches:
                if country_hint in _normalize(c["country"]):
                    return c
        return exact_matches[0]

    # Also match disambiguated entries like "Córdoba (Argentina)" when given "Córdoba, Argentina"
    if country_hint:
        for city in CITIES:
            base_name = _normalize(city["name"].split("(")[0])
            if base_name == target and country_hint in _normalize(city["country"]):
                return city
    return None


def geocode_city(query: str) -> dict | None:
    """Resolve any city in the world to coordinates + IANA timezone.

    1. Checks the fast built-in 80-city catalog (`find_city`).
    2. Falls back to the free, keyless Open-Meteo Geocoding API via stdlib `urllib.request`
       (4s timeout, no extra dependencies). Returns None cleanly if not found or offline.
    """
    import json
    import urllib.parse
    import urllib.request

    cleaned = (query or "").strip()
    if len(cleaned) < 2:
        return None

    local = find_city(cleaned)
    if local:
        return {
            "name": local["name"],
            "country": local["country"],
            "display_name": f"{local['name']}, {local['country']}",
            "lat": round(float(local["lat"]), 4),
            "lon": round(float(local["lon"]), 4),
            "tz": local["tz"],
            "timezone": local["tz"],
            "source": "catalogo_local",
        }

    parts = [p.strip() for p in cleaned.split(",") if p.strip()]
    city_part = parts[0]
    country_hint = _normalize(parts[-1]) if len(parts) > 1 else ""
    count = 5 if country_hint else 1

    params = urllib.parse.urlencode(
        {
            "name": city_part,
            "count": count,
            "language": "es",
            "format": "json",
        }
    )
    url = f"https://geocoding-api.open-meteo.com/v1/search?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "AstroLab-Open/2.0"})

    try:
        with urllib.request.urlopen(req, timeout=4.0) as resp:
            if resp.status != 200:
                return None
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None

    results = payload.get("results") or []
    if not results:
        return None

    chosen = results[0]
    if country_hint:
        for cand in results:
            cand_country = _normalize(str(cand.get("country", "")))
            cand_admin = _normalize(str(cand.get("admin1", "")))
            if country_hint in cand_country or country_hint in cand_admin:
                chosen = cand
                break

    lat = chosen.get("latitude")
    lon = chosen.get("longitude")
    tz = chosen.get("timezone")
    name = str(chosen.get("name") or city_part).strip()
    country = str(chosen.get("country") or "").strip()
    admin1 = str(chosen.get("admin1") or "").strip()

    if lat is None or lon is None or not tz:
        return None

    display_parts = [name]
    if admin1 and _normalize(admin1) != _normalize(name):
        display_parts.append(admin1)
    if country:
        display_parts.append(country)

    return {
        "name": name,
        "country": country,
        "admin1": admin1,
        "display_name": ", ".join(display_parts),
        "lat": round(float(lat), 4),
        "lon": round(float(lon), 4),
        "tz": str(tz),
        "timezone": str(tz),
        "source": "open-meteo",
    }
