"""Extrait les éléments nommés portant la balise ``wheelchair``."""

import csv
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

SECTORS = {
    "Sherbrooke": (45.395, -71.905, 45.412, -71.880),
    "Trois-Rivières": (46.335, -72.560, 46.352, -72.525),
    "Québec": (46.805, -71.225, 46.820, -71.195),
}

# Plusieurs serveurs sont prévus en cas d'indisponibilité.
OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.nchc.org.tw/api/interpreter",
]

OUTPUT_CSV = Path("data/processed/osm_wheelchair_centres_villes.csv")


def build_query(south: float, west: float, north: float, east: float) -> str:
    """Construit une requête pour une zone géographique."""
    bbox = f"({south},{west},{north},{east})"
    return (
        "[out:json][timeout:120];\n"
        "(\n"
        f'  node["wheelchair"]["name"]{bbox};\n'
        f'  way["wheelchair"]["name"]{bbox};\n'
        f'  relation["wheelchair"]["name"]{bbox};\n'
        ");\n"
        "out tags center;"
    )


def fetch_elements(query: str) -> list[dict]:
    """Interroge Overpass et retourne les éléments trouvés."""
    data = urllib.parse.urlencode({"data": query}).encode()
    erreur = None

    for endpoint in OVERPASS_ENDPOINTS:
        for tentative in range(1, 4):
            request = urllib.request.Request(
                endpoint,
                data=data,
                headers={"User-Agent": "GMQ710-mini-projet/1.0"},
            )
            try:
                with urllib.request.urlopen(request, timeout=120) as response:
                    return json.load(response).get("elements", [])
            except Exception as error:
                erreur = error
                print(f"Erreur Overpass ({tentative}/3) : {error}")
                time.sleep(5)

    raise RuntimeError(f"Impossible de joindre Overpass : {erreur}")


def main() -> None:
    """Extrait les éléments des trois centres-villes et crée un CSV."""
    lignes = []

    for ville, bbox in SECTORS.items():
        elements = fetch_elements(build_query(*bbox))
        print(f"{ville} : {len(elements)} éléments trouvés")

        for element in elements:
            tags = element.get("tags", {})
            lignes.append({
                "ville": ville,
                "nom": tags.get("name", ""),
                "wheelchair": tags.get("wheelchair", ""),
                "type_osm": element["type"],
                "id_osm": element["id"],
                "lien_osm": (
                    f"https://www.openstreetmap.org/"
                    f"{element['type']}/{element['id']}"
                ),
            })

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    colonnes = [
        "ville", "nom", "wheelchair", "type_osm", "id_osm", "lien_osm"
    ]
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(lignes)

    print(f"{len(lignes)} lignes enregistrées dans : {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
