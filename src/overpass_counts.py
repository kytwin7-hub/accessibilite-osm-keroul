"""Compte les éléments OSM portant la balise ``wheelchair`` dans chaque ville.

Les résultats (nodes, ways et relations) sont affichés et enregistrés avec
la date d'extraction. Plusieurs serveurs Overpass sont essayés en cas d'erreur.
"""
import datetime
import json
import time
import urllib.parse
import urllib.request

# Serveurs Overpass essayés dans cet ordre.
OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.nchc.org.tw/api/interpreter",
]

CITIES = ["Sherbrooke", "Trois-Rivières", "Québec", "Drummondville"]

OUTPUT_PATH = "data/raw/overpass_counts_villes.json"


def count_elements(city: str, element_type: str) -> int:
    """Compte un type d’élément OSM portant la balise ``wheelchair``."""
    query = f"""[out:json][timeout:120];
area["name"="{city}"]["admin_level"="8"]->.a;
{element_type}["wheelchair"](area.a);
out count;"""
    data = urllib.parse.urlencode({"data": query}).encode()
    last_error: Exception | None = None
    for endpoint in OVERPASS_ENDPOINTS:
        for attempt in range(3):
            request = urllib.request.Request(
                endpoint, data=data, headers={"User-Agent": "GMQ710-mini-projet/1.0"})
            try:
                with urllib.request.urlopen(request, timeout=180) as response:
                    result = json.load(response)
                return int(result["elements"][0]["tags"]["total"])
            except Exception as error:  # En cas d’erreur, réessayer puis changer de serveur
                last_error = error
                print(f"  {endpoint} tentative {attempt + 1} : {error}")
                time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"Overpass injoignable pour {city} ({element_type}) : {last_error}")


def count_city(city: str) -> dict[str, int]:
    """Compte les nodes, ways et relations d’une ville."""
    nodes = count_elements(city, "node")
    ways = count_elements(city, "way")
    relations = count_elements(city, "relation")
    return {"nodes": nodes, "ways": ways, "relations": relations,
            "total": nodes + ways + relations}


def main() -> None:
    """Compte les éléments de chaque ville et enregistre les résultats."""
    output = {"date_extraction": datetime.date.today().isoformat(), "villes": {}}
    for city in CITIES:
        output["villes"][city] = count_city(city)
        print(city, output["villes"][city])
    from pathlib import Path
    Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)
    print(f"Résultats enregistrés dans : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
