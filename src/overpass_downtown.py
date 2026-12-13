"""Extrait les établissements nommés des trois centres-villes avec Overpass.

Les réponses brutes sont enregistrées en JSON. Un résumé CSV contient le nom,
la catégorie, l’adresse, la balise wheelchair et la date d’extraction.
"""
import csv
import datetime
import json
import time
import urllib.parse
import urllib.request

OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.nchc.org.tw/api/interpreter",
]

# Zones des centres-villes : (sud, ouest, nord, est), en WGS84.
SECTORS = {
    "sherbrooke": (45.395, -71.905, 45.412, -71.880),
    "trois-rivieres": (46.335, -72.560, 46.352, -72.525),
    "quebec": (46.805, -71.225, 46.820, -71.195),
}

ESTABLISHMENT_KEYS = ["amenity", "shop", "tourism", "leisure", "office"]

SUMMARY_PATH = "data/processed/osm_centre_ville_resume.csv"


def run_overpass(query: str) -> dict:
    """Exécute une requête Overpass avec plusieurs tentatives."""
    last_error: Exception | None = None
    for endpoint in OVERPASS_ENDPOINTS:
        for attempt in range(1, 4):
            try:
                data = urllib.parse.urlencode({"data": query}).encode()
                request = urllib.request.Request(endpoint, data=data)
                with urllib.request.urlopen(request, timeout=300) as response:
                    return json.load(response)
            except Exception as error:  # En cas d’erreur réseau ou serveur, réessayer
                last_error = error
                print(f"  {endpoint} tentative {attempt} : {error}")
                time.sleep(5)
    raise RuntimeError(f"Overpass injoignable : {last_error}")


def build_query(bbox: tuple[float, float, float, float]) -> str:
    """Construit la requête Overpass pour une zone donnée."""
    south, west, north, east = bbox
    clauses = []
    for key in ESTABLISHMENT_KEYS:
        for element_type in ("node", "way", "relation"):
            clauses.append(f'{element_type}["{key}"]["name"]({south},{west},{north},{east});')
    body = "\n  ".join(clauses)
    return f"[out:json][timeout:300];\n(\n  {body}\n);\nout center tags;"


def element_coordinates(element: dict) -> tuple[float | None, float | None]:
    """Retourne les coordonnées de l’élément ou son centre."""
    if element["type"] == "node":
        return element.get("lat"), element.get("lon")
    center = element.get("center", {})
    return center.get("lat"), center.get("lon")


def element_category(tags: dict) -> str:
    """Retourne la première catégorie trouvée."""
    for key in ESTABLISHMENT_KEYS:
        if key in tags:
            return f"{key}={tags[key]}"
    return ""


def element_address(tags: dict) -> str:
    """Construit l’adresse à partir des balises disponibles."""
    number = tags.get("addr:housenumber", "")
    street = tags.get("addr:street", "")
    return f"{number} {street}".strip()


def extract_sector(city: str, bbox: tuple[float, float, float, float],
                   extraction_date: str) -> list[dict]:
    """Extrait une zone, enregistre le JSON et prépare les lignes CSV."""
    result = run_overpass(build_query(bbox))
    from pathlib import Path
    raw_path = f"data/raw/osm_centre_ville_{city}.json"
    Path(raw_path).parent.mkdir(parents=True, exist_ok=True)
    with open(raw_path, "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False)
    rows = []
    for element in result.get("elements", []):
        tags = element.get("tags", {})
        latitude, longitude = element_coordinates(element)
        rows.append({
            "ville": city,
            "osm_type": element["type"],
            "osm_id": element["id"],
            "nom": tags.get("name", ""),
            "categorie": element_category(tags),
            "adresse": element_address(tags),
            "wheelchair": tags.get("wheelchair", ""),
            "lat": latitude,
            "lon": longitude,
            "date_extraction": extraction_date,
        })
    with_wheelchair = sum(1 for row in rows if row["wheelchair"])
    print(f"{city}: {len(rows)} établissements nommés, {with_wheelchair} avec "
          f"attribut wheelchair -> {raw_path}")
    return rows


def main() -> None:
    """Extrait les trois zones et crée le fichier CSV récapitulatif."""
    extraction_date = datetime.date.today().isoformat()
    all_rows: list[dict] = []
    for city, bbox in SECTORS.items():
        all_rows.extend(extract_sector(city, bbox, extraction_date))
    from pathlib import Path
    Path(SUMMARY_PATH).parent.mkdir(parents=True, exist_ok=True)
    if not all_rows:
        raise ValueError("Aucun établissement trouvé dans les zones sélectionnées.")

    with open(SUMMARY_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(all_rows[0].keys()))
        writer.writeheader()
        writer.writerows(all_rows)
    print(f"Résumé : {len(all_rows)} lignes enregistrées dans : {SUMMARY_PATH}")


if __name__ == "__main__":
    main()
